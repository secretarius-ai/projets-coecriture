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
