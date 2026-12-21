"""Contrôle d'intégrité hors ligne des traces et des preuves OpenTimestamps."""

from __future__ import annotations

import hashlib
from pathlib import Path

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
    """Vérifie textes/ : README, paires .md/.ots et digest SHA-256."""
    directory = Path(directory)
    if not directory.exists():
        return
    if not directory.is_dir():
        raise CheckError(f"{directory} n'est pas un dossier.")

    articles = sorted(path for path in directory.iterdir() if path.is_dir())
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

    markdown_files = sorted(
        path
        for path in article.rglob("*.md")
        if path.is_file() and path.name != "README.md"
    )
    ots_files = sorted(path for path in article.rglob("*.ots") if path.is_file())

    expected_ots = {Path(str(path) + ".ots") for path in markdown_files}
    actual_ots = set(ots_files)

    for markdown in markdown_files:
        ots_path = Path(str(markdown) + ".ots")
        if not ots_path.is_file():
            errors.append(f"Preuve manquante pour {markdown.relative_to(article).as_posix()}")
            continue
        errors.extend(_check_digest(markdown, ots_path, article))

    for ots_path in sorted(actual_ots - expected_ots):
        errors.append(f"Preuve orpheline : {ots_path.relative_to(article).as_posix()}")

    return errors


def _check_digest(markdown: Path, ots_path: Path, article: Path) -> list[str]:
    relative_md = markdown.relative_to(article).as_posix()
    relative_ots = ots_path.relative_to(article).as_posix()
    try:
        digest = parse_ots_sha256_digest(ots_path.read_bytes())
    except CheckError as exc:
        return [f"{relative_ots} : {exc}"]

    actual = hashlib.sha256(markdown.read_bytes()).digest()
    if actual != digest:
        return [f"Digest SHA-256 divergent pour {relative_md}"]
    return []
