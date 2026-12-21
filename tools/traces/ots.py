"""Horodatage et mise à niveau OpenTimestamps, hors logique métier des traces."""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from pathlib import Path

Runner = Callable[[list[str]], subprocess.CompletedProcess[str]]


class OtsError(RuntimeError):
    """Le binaire ots a échoué ou n'a pas pu être exécuté."""


def default_runner(args: list[str]) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            args,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError as exc:
        raise OtsError(f"Binaire ots introuvable : {args[0]}") from exc


def stamp_directory(directory: Path, runner: Runner | None = None) -> None:
    """Estampille chaque fichier de trace Markdown, sans toucher aux README."""
    directory = Path(directory)
    if not directory.is_dir():
        raise OtsError(f"Dossier introuvable : {directory}")

    run = runner or default_runner
    for markdown in _trace_markdown_files(directory):
        ots_path = Path(str(markdown) + ".ots")
        if ots_path.exists():
            continue
        result = run(["ots", "stamp", str(markdown)])
        if result.returncode != 0:
            detail = (result.stderr or result.stdout or "échec de ots stamp").strip()
            raise OtsError(detail)


def upgrade_directory(directory: Path, runner: Runner | None = None) -> dict[str, list[str]]:
    """Met à niveau tous les fichiers .ots et retourne un bilan structuré."""
    directory = Path(directory)
    report: dict[str, list[str]] = {
        "upgraded": [],
        "already_complete": [],
        "pending": [],
        "errors": [],
    }
    if not directory.is_dir():
        raise OtsError(f"Dossier introuvable : {directory}")

    run = runner or default_runner
    for ots_path in sorted(directory.rglob("*.ots")):
        relative = ots_path.relative_to(directory).as_posix()
        result = run(["ots", "upgrade", str(ots_path)])
        output = f"{result.stdout or ''}\n{result.stderr or ''}".lower()
        if result.returncode != 0:
            report["errors"].append(relative)
        elif "pending" in output:
            report["pending"].append(relative)
        elif "already" in output:
            report["already_complete"].append(relative)
        else:
            report["upgraded"].append(relative)
    return report


def _trace_markdown_files(directory: Path) -> list[Path]:
    files = [
        path
        for path in directory.rglob("*.md")
        if path.is_file() and path.name != "README.md"
    ]
    return sorted(files)
