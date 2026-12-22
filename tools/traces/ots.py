"""Horodatage et mise à niveau OpenTimestamps, hors logique métier des traces."""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from pathlib import Path

from traces.files import is_infrastructure_relative, traceable_files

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
    """Estampille chaque fichier traçable, sans toucher aux README ni aux .ots."""
    directory = Path(directory)
    if not directory.is_dir():
        raise OtsError(f"Dossier introuvable : {directory}")

    run = runner or default_runner
    for target in traceable_files(directory):
        ots_path = Path(str(target) + ".ots")
        if ots_path.exists():
            continue
        result = run(["ots", "stamp", str(target)])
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
        if is_infrastructure_relative(ots_path, directory):
            continue
        relative = ots_path.relative_to(directory).as_posix()
        bak_path = Path(str(ots_path) + ".bak")
        bak_existed = bak_path.exists()
        result = run(["ots", "upgrade", str(ots_path)])
        if (
            not bak_existed
            and bak_path.is_file()
            and ots_path.is_file()
        ):
            bak_path.unlink()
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
