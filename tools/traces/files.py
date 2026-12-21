"""Sélection des fichiers traçables d'un répertoire de projet."""

from __future__ import annotations

from pathlib import Path


def is_hidden_relative(path: Path, root: Path) -> bool:
    """Vrai si un composant du chemin relatif commence par un point."""
    try:
        relative = path.relative_to(root)
    except ValueError:
        return path.name.startswith(".")
    return any(part.startswith(".") for part in relative.parts)


def traceable_files(directory: Path) -> list[Path]:
    """Liste les fichiers à horodater et contrôler dans un projet.

    Sont exclus : README.md, les preuves ``*.ots``, et tout fichier ou
    dossier dont le nom commence par un point.
    """
    directory = Path(directory)
    files: list[Path] = []
    for path in directory.rglob("*"):
        if not path.is_file():
            continue
        if is_hidden_relative(path, directory):
            continue
        if path.name == "README.md":
            continue
        if path.name.endswith(".ots"):
            continue
        files.append(path)
    return sorted(files)


def proof_files(directory: Path) -> list[Path]:
    """Liste les preuves ``*.ots`` visibles d'un projet."""
    directory = Path(directory)
    files: list[Path] = []
    for path in directory.rglob("*.ots"):
        if not path.is_file():
            continue
        if is_hidden_relative(path, directory):
            continue
        files.append(path)
    return sorted(files)
