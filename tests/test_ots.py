"""Tests des commandes stamp et upgrade, sans accès réseau."""

from __future__ import annotations

import hashlib
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest

from traces.check import check_directory
from traces.ots import OtsError, stamp_directory, upgrade_directory

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
OTS_VERSION = b"\x01"
OTS_OP_SHA256 = b"\x08"


def _build_ots(payload: bytes) -> bytes:
    digest = hashlib.sha256(payload).digest()
    return OTS_MAGIC + OTS_VERSION + OTS_OP_SHA256 + digest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


class FakeRunner:
    def __init__(self, handler):
        self.handler = handler
        self.calls: list[list[str]] = []

    def __call__(self, args: list[str]) -> subprocess.CompletedProcess[str]:
        self.calls.append(list(args))
        return self.handler(args)


def _ok(stdout: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(args=[], returncode=0, stdout=stdout, stderr="")


def _fail(stderr: str = "calendar unavailable") -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(args=[], returncode=1, stdout="", stderr=stderr)


def _write_trace_tree(base: Path) -> Path:
    article = base / "article"
    (article / "01-deepseek").mkdir(parents=True)
    (article / "02-scriptor").mkdir()
    (article / "README.md").write_text("# Article\n", encoding="utf-8")
    (article / "01-deepseek" / "conversation.md").write_text("trace A\n", encoding="utf-8")
    (article / "02-scriptor" / "session.md").write_text("trace B\n", encoding="utf-8")
    return article


def test_stamp_timestamps_trace_markdown_but_not_readme(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        assert args[0] == "ots"
        assert args[1] == "stamp"
        target = Path(args[2])
        assert target.name != "README.md"
        Path(str(target) + ".ots").write_bytes(b"proof")
        return _ok()

    runner = FakeRunner(handler)
    stamp_directory(article, runner=runner)

    stamped = sorted(Path(call[2]).name for call in runner.calls)
    assert stamped == ["conversation.md", "session.md"]
    assert (article / "01-deepseek" / "conversation.md.ots").is_file()
    assert (article / "02-scriptor" / "session.md.ots").is_file()
    assert not (article / "README.md.ots").exists()


def test_stamp_is_idempotent_when_ots_already_exists(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    existing = article / "01-deepseek" / "conversation.md.ots"
    existing.write_bytes(b"original-proof")
    (article / "02-scriptor" / "session.md.ots").write_bytes(b"other-proof")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        raise AssertionError(f"ots ne doit pas être rappelé : {args}")

    runner = FakeRunner(handler)
    stamp_directory(article, runner=runner)

    assert runner.calls == []
    assert existing.read_bytes() == b"original-proof"


def test_stamp_error_raises_and_does_not_overwrite_existing_ots(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    existing = article / "01-deepseek" / "conversation.md.ots"
    existing.write_bytes(b"keep-me")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        target = Path(args[2])
        if target.name == "session.md":
            return _fail("calendar server unavailable")
        Path(str(target) + ".ots").write_bytes(b"new-proof")
        return _ok()

    runner = FakeRunner(handler)
    with pytest.raises(OtsError, match="calendar server unavailable"):
        stamp_directory(article, runner=runner)

    assert existing.read_bytes() == b"keep-me"


def test_upgrade_returns_structured_report(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    pending = article / "01-deepseek" / "conversation.md.ots"
    complete = article / "02-scriptor" / "session.md.ots"
    pending.write_bytes(b"pending-proof")
    complete.write_bytes(b"complete-proof")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        assert args[0] == "ots"
        assert args[1] == "upgrade"
        target = Path(args[2])
        if target.name == "conversation.md.ots":
            target.write_bytes(b"upgraded-proof")
            return _ok("Success! Timestamp complete")
        return _ok("Timestamp already complete")

    runner = FakeRunner(handler)
    report = upgrade_directory(article, runner=runner)

    assert report["upgraded"] == ["01-deepseek/conversation.md.ots"]
    assert report["already_complete"] == ["02-scriptor/session.md.ots"]
    assert report["pending"] == []
    assert report["errors"] == []
    assert pending.read_bytes() == b"upgraded-proof"


def test_upgrade_removes_ots_bak_created_by_ots_upgrade_and_check_passes(
    tmp_path: Path,
) -> None:
    """Régression : ots upgrade crée <fichier>.ots.bak, ce qui faisait échouer check."""
    root = tmp_path / "repo"
    article = root / "article"
    source = article / "01-deepseek"
    source.mkdir(parents=True)
    (article / "README.md").write_text("# Article\n", encoding="utf-8")
    payload = b"trace A\n"
    (source / "conversation.md").write_bytes(payload)
    ots_path = source / "conversation.md.ots"
    original_proof = _build_ots(payload)
    ots_path.write_bytes(original_proof)

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        assert args[0] == "ots"
        assert args[1] == "upgrade"
        target = Path(args[-1])
        bak_path = Path(str(target) + ".bak")
        bak_path.write_bytes(target.read_bytes())
        target.write_bytes(original_proof)
        return _ok("Success! Timestamp complete")

    upgrade_directory(root, runner=FakeRunner(handler))

    leftover_baks = sorted(path.relative_to(root).as_posix() for path in root.rglob("*.ots.bak"))
    assert leftover_baks == []
    check_directory(root)


def test_upgrade_does_not_delete_preexisting_ots_bak(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    ots_path = article / "01-deepseek" / "conversation.md.ots"
    ots_path.write_bytes(b"pending-proof")
    (article / "02-scriptor" / "session.md.ots").write_bytes(b"complete-proof")
    preexisting_bak = Path(str(ots_path) + ".bak")
    preexisting_bak.write_bytes(b"keep-this-backup")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        target = Path(args[-1])
        if target == ots_path:
            return _fail("Could not backup timestamp: already exists")
        return _ok("Timestamp already complete")

    report = upgrade_directory(article, runner=FakeRunner(handler))

    assert preexisting_bak.read_bytes() == b"keep-this-backup"
    assert report["errors"] == ["01-deepseek/conversation.md.ots"]


def test_upgrade_classifies_pending_and_errors(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    (article / "01-deepseek" / "conversation.md.ots").write_bytes(b"pending")
    (article / "02-scriptor" / "session.md.ots").write_bytes(b"broken")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        target = Path(args[2])
        if target.name == "conversation.md.ots":
            return _ok("Pending confirmation in Bitcoin blockchain")
        return _fail("upgrade failed")

    report = upgrade_directory(article, runner=FakeRunner(handler))

    assert report["pending"] == ["01-deepseek/conversation.md.ots"]
    assert report["errors"] == ["02-scriptor/session.md.ots"]
    assert report["upgraded"] == []
    assert report["already_complete"] == []


def _install_fake_ots(bin_dir: Path, script: str) -> None:
    bin_dir.mkdir()
    ots = bin_dir / "ots"
    ots.write_text(script, encoding="utf-8")
    ots.chmod(ots.stat().st_mode | stat.S_IEXEC)


def _run_cli(args: list[str], path_prefix: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(TOOLS) if not existing else f"{TOOLS}{os.pathsep}{existing}"
    env["PATH"] = f"{path_prefix}{os.pathsep}{env.get('PATH', '')}"
    return subprocess.run(
        [sys.executable, "-m", "traces", *args],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def _write_project_with_resources(base: Path) -> Path:
    project = base / "projet"
    (project / "01-deepseek").mkdir(parents=True)
    (project / "ressources").mkdir()
    (project / "README.md").write_text("# Projet\n", encoding="utf-8")
    (project / "01-deepseek" / "conversation.md").write_text("trace A\n", encoding="utf-8")
    (project / "notes.txt").write_text("notes\n", encoding="utf-8")
    (project / "table.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    (project / "meta.json").write_text('{"ok": true}\n', encoding="utf-8")
    (project / "ressources" / "annexe.pdf").write_bytes(b"%PDF-1.4\xff\xfe binary")
    (project / "ressources" / "schema.png").write_bytes(b"\x89PNG\r\n\x1a\n\x00\xff")
    (project / "ressources" / "brut.bin").write_bytes(bytes(range(256)))
    (project / ".secret").write_bytes(b"hidden-file")
    hidden_dir = project / ".cache"
    hidden_dir.mkdir()
    (hidden_dir / "ignored.md").write_text("ne pas horodater\n", encoding="utf-8")
    (project / "01-deepseek" / "conversation.md.ots").write_bytes(b"existing-proof")
    return project


def test_stamp_timestamps_all_project_files_except_readme_ots_and_hidden(
    tmp_path: Path,
) -> None:
    project = _write_project_with_resources(tmp_path)

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        assert args[0] == "ots"
        assert args[1] == "stamp"
        target = Path(args[2])
        assert target.name != "README.md"
        assert not target.name.endswith(".ots")
        assert not any(part.startswith(".") for part in target.relative_to(project).parts)
        Path(str(target) + ".ots").write_bytes(b"proof")
        return _ok()

    runner = FakeRunner(handler)
    stamp_directory(project, runner=runner)

    stamped = sorted(Path(call[2]).relative_to(project).as_posix() for call in runner.calls)
    assert stamped == [
        "meta.json",
        "notes.txt",
        "ressources/annexe.pdf",
        "ressources/brut.bin",
        "ressources/schema.png",
        "table.csv",
    ]
    assert (project / "notes.txt.ots").is_file()
    assert (project / "table.csv.ots").is_file()
    assert (project / "meta.json.ots").is_file()
    assert (project / "ressources" / "annexe.pdf.ots").is_file()
    assert (project / "ressources" / "schema.png.ots").is_file()
    assert (project / "ressources" / "brut.bin.ots").is_file()
    assert (project / "01-deepseek" / "conversation.md.ots").read_bytes() == b"existing-proof"
    assert not (project / "README.md.ots").exists()
    assert not (project / ".secret.ots").exists()
    assert not (project / ".cache" / "ignored.md.ots").exists()


def test_stamp_binary_resource_is_idempotent_when_ots_exists(tmp_path: Path) -> None:
    project = _write_project_with_resources(tmp_path)
    existing = project / "ressources" / "annexe.pdf.ots"
    existing.write_bytes(b"original-binary-proof")
    for relative in (
        "01-deepseek/conversation.md",
        "notes.txt",
        "table.csv",
        "meta.json",
        "ressources/schema.png",
        "ressources/brut.bin",
    ):
        Path(str(project / relative) + ".ots").write_bytes(b"other-proof")

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        raise AssertionError(f"ots ne doit pas être rappelé : {args}")

    runner = FakeRunner(handler)
    stamp_directory(project, runner=runner)

    assert runner.calls == []
    assert existing.read_bytes() == b"original-binary-proof"


def test_upgrade_on_repo_root_ignores_infrastructure_directories(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    project = root / "nee-pour-compter"
    source = project / "01-deepseek"
    source.mkdir(parents=True)
    (project / "README.md").write_text("# Projet\n", encoding="utf-8")
    project_ots = source / "conversation.md.ots"
    project_ots.write_bytes(b"project-proof")

    ignored_ots: list[Path] = []
    for name in (
        "tools",
        "tests",
        "__pycache__",
        "build",
        "dist",
        "venv",
        "traces.egg-info",
        ".github",
    ):
        directory = root / name
        directory.mkdir()
        ots_path = directory / "ignored.md.ots"
        ots_path.write_bytes(b"infra-proof")
        ignored_ots.append(ots_path)

    def handler(args: list[str]) -> subprocess.CompletedProcess[str]:
        target = Path(args[2])
        assert target == project_ots
        return _ok("Timestamp already complete")

    runner = FakeRunner(handler)
    report = upgrade_directory(root, runner=runner)

    assert [Path(call[2]) for call in runner.calls] == [project_ots]
    assert report["already_complete"] == ["nee-pour-compter/01-deepseek/conversation.md.ots"]
    assert report["errors"] == []
    for ots_path in ignored_ots:
        assert ots_path.read_bytes() == b"infra-proof"


def test_cli_stamp_returns_nonzero_on_ots_error(tmp_path: Path) -> None:
    article = _write_trace_tree(tmp_path)
    existing = article / "01-deepseek" / "conversation.md.ots"
    existing.write_bytes(b"keep-me")
    fake_bin = tmp_path / "bin"
    _install_fake_ots(
        fake_bin,
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "sys.stderr.write('calendar server unavailable\\n')\n"
        "sys.exit(1)\n",
    )

    result = _run_cli(["stamp", str(article)], fake_bin)

    assert result.returncode != 0
    assert existing.read_bytes() == b"keep-me"
    assert not (article / "02-scriptor" / "session.md.ots").exists()
