"""Tests du contrôle d'intégrité hors ligne."""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
OTS_VERSION = b"\x01"
OTS_OP_SHA256 = b"\x08"


def build_ots(payload: bytes) -> bytes:
    digest = hashlib.sha256(payload).digest()
    return OTS_MAGIC + OTS_VERSION + OTS_OP_SHA256 + digest


def _run_check(directory: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(TOOLS) if not existing else f"{TOOLS}{os.pathsep}{existing}"
    return subprocess.run(
        [sys.executable, "-m", "traces", "check", str(directory)],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def _write_valid_article(textes: Path) -> Path:
    article = textes / "nee-pour-compter"
    source = article / "01-deepseek"
    source.mkdir(parents=True)
    (article / "README.md").write_text("# Née pour compter\n", encoding="utf-8")
    markdown = source / "conversation.md"
    payload = b"Trace expurgee.\n"
    markdown.write_bytes(payload)
    (source / "conversation.md.ots").write_bytes(build_ots(payload))
    return article


def test_missing_textes_directory_is_valid(tmp_path: Path) -> None:
    result = _run_check(tmp_path / "textes")
    assert result.returncode == 0, result.stderr


def test_empty_textes_directory_is_valid(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    textes.mkdir()
    result = _run_check(textes)
    assert result.returncode == 0, result.stderr


def test_conforming_article_folder_passes(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    _write_valid_article(textes)
    result = _run_check(textes)
    assert result.returncode == 0, result.stderr


def test_missing_readme_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_valid_article(textes)
    (article / "README.md").unlink()
    result = _run_check(textes)
    assert result.returncode != 0


def test_markdown_without_ots_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_valid_article(textes)
    (article / "01-deepseek" / "conversation.md.ots").unlink()
    result = _run_check(textes)
    assert result.returncode != 0


def test_orphan_ots_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_valid_article(textes)
    (article / "01-deepseek" / "orphan.md.ots").write_bytes(build_ots(b"ghost"))
    result = _run_check(textes)
    assert result.returncode != 0


def test_modified_markdown_fails_digest_check(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_valid_article(textes)
    (article / "01-deepseek" / "conversation.md").write_bytes(b"Trace modifiee.\n")
    result = _run_check(textes)
    assert result.returncode != 0


def test_corrupted_ots_header_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_valid_article(textes)
    ots_path = article / "01-deepseek" / "conversation.md.ots"
    corrupted = b"\x00NotATimestamp" + ots_path.read_bytes()[14:]
    ots_path.write_bytes(corrupted)
    result = _run_check(textes)
    assert result.returncode != 0


def _write_project_with_binary_resource(textes: Path) -> Path:
    article = _write_valid_article(textes)
    resource_dir = article / "ressources"
    resource_dir.mkdir()
    payload = b"%PDF-1.4\xff\xfe\x00binary"
    (resource_dir / "annexe.pdf").write_bytes(payload)
    (resource_dir / "annexe.pdf.ots").write_bytes(build_ots(payload))
    (article / "notes.txt").write_text("notes\n", encoding="utf-8")
    (article / "notes.txt.ots").write_bytes(build_ots(b"notes\n"))
    (article / "table.csv").write_text("a,b\n", encoding="utf-8")
    (article / "table.csv.ots").write_bytes(build_ots(b"a,b\n"))
    (article / "meta.json").write_text("{}\n", encoding="utf-8")
    (article / "meta.json.ots").write_bytes(build_ots(b"{}\n"))
    png = b"\x89PNG\r\n\x1a\n\x00\xff"
    (resource_dir / "schema.png").write_bytes(png)
    (resource_dir / "schema.png.ots").write_bytes(build_ots(png))
    return article


def test_project_with_stamped_binary_resources_passes(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    _write_project_with_binary_resource(textes)
    result = _run_check(textes)
    assert result.returncode == 0, result.stderr


def test_binary_resource_without_ots_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_project_with_binary_resource(textes)
    (article / "ressources" / "annexe.pdf.ots").unlink()
    result = _run_check(textes)
    assert result.returncode != 0


def test_modified_binary_resource_fails_digest_check(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_project_with_binary_resource(textes)
    (article / "ressources" / "annexe.pdf").write_bytes(b"%PDF-1.4 modified\xff")
    result = _run_check(textes)
    assert result.returncode != 0


def test_orphan_ots_for_missing_binary_fails(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_project_with_binary_resource(textes)
    (article / "ressources" / "fantome.pdf.ots").write_bytes(build_ots(b"ghost"))
    result = _run_check(textes)
    assert result.returncode != 0


def test_readme_ots_and_hidden_files_are_ignored(tmp_path: Path) -> None:
    textes = tmp_path / "textes"
    article = _write_project_with_binary_resource(textes)
    (article / ".secret").write_bytes(b"\xff hidden")
    hidden_dir = article / ".cache"
    hidden_dir.mkdir()
    (hidden_dir / "ignored.bin").write_bytes(b"\x00\xff")
    (hidden_dir / "ignored.bin.ots").write_bytes(build_ots(b"\x00\xff"))
    result = _run_check(textes)
    assert result.returncode == 0, result.stderr
    assert not (article / "README.md.ots").exists()


INFRASTRUCTURE_DIRS = (
    "tools",
    "tests",
    "__pycache__",
    "build",
    "dist",
    "venv",
    "traces.egg-info",
    ".github",
    ".git",
)


def _write_infrastructure_dirs(root: Path) -> None:
    for name in INFRASTRUCTURE_DIRS:
        directory = root / name
        directory.mkdir()
        (directory / "README.md").write_text(f"# {name}\n", encoding="utf-8")
        (directory / "ignored.py").write_text("print('infra')\n", encoding="utf-8")


def test_check_on_repo_root_ignores_infrastructure_and_validates_slug_projects(
    tmp_path: Path,
) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    _write_infrastructure_dirs(root)
    _write_valid_article(root)

    result = _run_check(root)

    assert result.returncode == 0, result.stderr


def test_check_on_repo_root_fails_when_slug_project_is_incomplete(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    _write_infrastructure_dirs(root)
    article = _write_valid_article(root)
    (article / "01-deepseek" / "conversation.md.ots").unlink()

    result = _run_check(root)

    assert result.returncode != 0
    assert "nee-pour-compter" in result.stderr or "conversation.md" in result.stderr

