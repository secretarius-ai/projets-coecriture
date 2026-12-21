"""Sélection des fichiers traçables d'un répertoire de projet."""

from __future__ import annotations

from pathlib import Path

INFRASTRUCTURE_DIR_NAMES = frozenset(
    {
        "tools",
        "tests",
        "__pycache__",
        "build",
        "dist",
        "venv",
    }
)


def is_infrastructure_dir_name(name: str) -> bool:
    """Vrai pour un dossier technique à ignorer à la racine du dépôt."""
    return (
        name in INFRASTRUCTURE_DIR_NAMES
        or name.endswith(".egg-info")
        or name.startswith(".")
    )


def is_infrastructure_relative(path: Path, root: Path) -> bool:
    """Vrai si le premier composant relatif est un dossier technique ou caché."""
    try:
        relative = path.relative_to(root)
    except ValueError:
        return is_infrastructure_dir_name(path.name)
    if not relative.parts:
        return False
    return is_infrastructure_dir_name(relative.parts[0])


def project_directories(root: Path) -> list[Path]:
    """Liste les dossiers `<slug>/` à contrôler à la racine d'un dépôt."""
    root = Path(root)
    return sorted(
        path
        for path in root.iterdir()
        if path.is_dir() and not is_infrastructure_dir_name(path.name)
    )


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
