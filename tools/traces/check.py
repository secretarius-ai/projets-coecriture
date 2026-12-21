"""Contrôle d'intégrité hors ligne des traces et des preuves OpenTimestamps."""

from __future__ import annotations

import hashlib
from pathlib import Path

from traces.files import is_hidden_relative, proof_files, traceable_files

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
OTS_VERSION = 0x01
OTS_OP_SHA256 = 0x08
OTS_HEADER_LENGTH = len(OTS_MAGIC) + 1 + 1 + 32


class CheckError(ValueError):
    """Le dossier de traces n'est pas conforme."""


def parse_ots_sha256_digest(data: bytes) -> bytes:
    """Lit l'en-tête d'une preuve détachée et retourne le digest SHA-256."""
    if len(data) < OTS_HEADER_LENGTH:
        raise CheckError("Fichier .ots trop court ou corrompu.")
    if not data.startswith(OTS_MAGIC):
        raise CheckError("En-tête magique OpenTimestamps invalide.")
    version = data[len(OTS_MAGIC)]
    operation = data[len(OTS_MAGIC) + 1]
    if version != OTS_VERSION:
        raise CheckError(f"Version OpenTimestamps non supportée : {version}.")
    if operation != OTS_OP_SHA256:
        raise CheckError("L'opération de hachage de la preuve n'est pas SHA-256.")
    start = len(OTS_MAGIC) + 2
    return data[start : start + 32]


def check_directory(directory: Path) -> None:
    """Vérifie un dossier racine : README, fichiers traçables et digest SHA-256."""
    directory = Path(directory)
    if not directory.exists():
        return
    if not directory.is_dir():
        raise CheckError(f"{directory} n'est pas un dossier.")

    articles = sorted(
        path
        for path in directory.iterdir()
        if path.is_dir() and not is_hidden_relative(path, directory)
    )
    errors: list[str] = []
    for article in articles:
        errors.extend(_check_article(article))

    if errors:
        raise CheckError("\n".join(errors))


def _check_article(article: Path) -> list[str]:
    errors: list[str] = []
    readme = article / "README.md"
    if not readme.is_file():
        errors.append(f"README.md manquant dans {article.name}/")

    tracked = traceable_files(article)
    ots_files = proof_files(article)

    expected_ots = {Path(str(path) + ".ots") for path in tracked}
    actual_ots = set(ots_files)

    for tracked_file in tracked:
        ots_path = Path(str(tracked_file) + ".ots")
        if not ots_path.is_file():
            errors.append(
                f"Preuve manquante pour {tracked_file.relative_to(article).as_posix()}"
            )
            continue
        errors.extend(_check_digest(tracked_file, ots_path, article))

    for ots_path in sorted(actual_ots - expected_ots):
        errors.append(f"Preuve orpheline : {ots_path.relative_to(article).as_posix()}")

    return errors


def _check_digest(tracked_file: Path, ots_path: Path, article: Path) -> list[str]:
    relative_file = tracked_file.relative_to(article).as_posix()
    relative_ots = ots_path.relative_to(article).as_posix()
    try:
        digest = parse_ots_sha256_digest(ots_path.read_bytes())
    except CheckError as exc:
        return [f"{relative_ots} : {exc}"]

    actual = hashlib.sha256(tracked_file.read_bytes()).digest()
    if actual != digest:
        return [f"Digest SHA-256 divergent pour {relative_file}"]
    return []
