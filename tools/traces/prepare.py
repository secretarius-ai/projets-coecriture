"""Préparation d'un dossier de traces à partir d'un manifeste local."""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path

from traces.readme import render_article_readme
from traces.redaction import RedactionError, apply_redactions

REQUIRED_METADATA = ("titre", "date", "presentation", "statut")
REQUIRED_SOURCE_FIELDS = ("dossier", "fichier", "chemin", "date_export")
REQUIRED_RESOURCE_FIELDS = ("dossier", "fichier", "chemin")
REQUIRED_RESULT_FIELDS = ("dossier", "fichier", "chemin")
REQUIRED_CUT_FIELDS = ("fichier", "passage", "raison")


class PrepareError(ValueError):
    """Le manifeste ou les sources ne permettent pas de préparer les traces."""


def prepare_traces(manifest_path: Path, out_dir: Path) -> None:
    """Valide le manifeste, rend les traces en mémoire, puis écrit atomiquement."""
    files = _render_all(manifest_path)
    _write_atomically(out_dir, files)


def _require_fields(payload: dict, fields: tuple[str, ...], context: str) -> None:
    for field in fields:
        if field not in payload or payload[field] in (None, ""):
            raise PrepareError(f"Champ obligatoire manquant dans {context} : {field}")


def _relative_output(entry: dict) -> str:
    return f"{entry['dossier']}/{entry['fichier']}"


def _render_all(manifest_path: Path) -> dict[str, str | bytes]:
    manifest_path = Path(manifest_path)
    if not manifest_path.is_file():
        raise PrepareError(f"Manifeste introuvable : {manifest_path}")

    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise PrepareError(f"Manifeste JSON invalide : {exc}") from exc

    if not isinstance(payload, dict):
        raise PrepareError("Le manifeste doit être un objet JSON.")

    for field in REQUIRED_METADATA:
        if field not in payload or payload[field] in (None, ""):
            raise PrepareError(f"Champ obligatoire manquant : {field}")

    statut = payload["statut"]
    if statut not in {"libre", "payant"}:
        raise PrepareError(f"Statut invalide : {statut!r}")

    sources = payload.get("sources")
    if not isinstance(sources, list) or not sources:
        raise PrepareError("Champ obligatoire manquant : sources")

    cuts = payload.get("coupes", [])
    if cuts is None:
        cuts = []
    if not isinstance(cuts, list):
        raise PrepareError("Le champ coupes doit être une liste.")

    ressources = payload.get("ressources", [])
    if ressources is None:
        ressources = []
    if not isinstance(ressources, list):
        raise PrepareError("Le champ ressources doit être une liste.")

    resultat = payload.get("resultat")
    if resultat is not None and not isinstance(resultat, dict):
        raise PrepareError("Le champ resultat doit être un objet.")

    base_dir = manifest_path.parent
    rendered_sources: list[dict] = []
    source_texts: dict[str, str] = {}
    occupied: set[str] = set()

    for source in sources:
        if not isinstance(source, dict):
            raise PrepareError("Chaque source doit être un objet.")
        for field in REQUIRED_SOURCE_FIELDS:
            if field not in source or source[field] in (None, ""):
                raise PrepareError(f"Champ obligatoire manquant dans une source : {field}")
        relative_out = _relative_output(source)
        if relative_out in occupied:
            raise PrepareError(f"Chemin de sortie en conflit : {relative_out}")
        source_path = (base_dir / source["chemin"]).resolve()
        if not source_path.is_file():
            raise PrepareError(f"Fichier source introuvable : {source['chemin']}")
        source_texts[relative_out] = source_path.read_text(encoding="utf-8")
        rendered_sources.append(source)
        occupied.add(relative_out)

    rendered_resources: list[dict] = []
    resource_bytes: dict[str, bytes] = {}
    binary_targets: set[str] = set()

    for ressource in ressources:
        if not isinstance(ressource, dict):
            raise PrepareError("Chaque ressource doit être un objet.")
        _require_fields(ressource, REQUIRED_RESOURCE_FIELDS, "une ressource")
        relative_out = _relative_output(ressource)
        if relative_out in occupied:
            raise PrepareError(f"Chemin de sortie en conflit : {relative_out}")
        resource_path = (base_dir / ressource["chemin"]).resolve()
        if not resource_path.is_file():
            raise PrepareError(f"Fichier ressource introuvable : {ressource['chemin']}")
        resource_bytes[relative_out] = resource_path.read_bytes()
        rendered_resources.append(ressource)
        occupied.add(relative_out)
        binary_targets.add(relative_out)

    rendered_result: dict | None = None
    result_bytes: bytes | None = None
    result_relative: str | None = None
    if resultat is not None:
        _require_fields(resultat, REQUIRED_RESULT_FIELDS, "resultat")
        result_relative = _relative_output(resultat)
        if result_relative in occupied:
            raise PrepareError(f"Chemin de sortie en conflit : {result_relative}")
        result_path = (base_dir / resultat["chemin"]).resolve()
        if not result_path.is_file():
            raise PrepareError(f"Fichier résultant introuvable : {resultat['chemin']}")
        result_bytes = result_path.read_bytes()
        rendered_result = resultat
        occupied.add(result_relative)

    cuts_by_file: dict[str, list[dict]] = {key: [] for key in source_texts}
    for cut in cuts:
        if not isinstance(cut, dict):
            raise PrepareError("Chaque coupe doit être un objet.")
        for field in REQUIRED_CUT_FIELDS:
            if field not in cut:
                raise PrepareError(f"Champ obligatoire manquant dans une coupe : {field}")
        target = cut["fichier"]
        if target in binary_targets:
            raise PrepareError(
                "Les coupes texte ne s'appliquent pas à une ressource binaire : "
                f"{target}"
            )
        if result_relative is not None and target == result_relative:
            raise PrepareError(
                "Les coupes texte ne s'appliquent pas au fichier résultant : "
                f"{target}"
            )
        if target not in cuts_by_file:
            raise PrepareError(f"Coupe associée à un fichier inconnu : {target}")
        cuts_by_file[target].append(cut)

    files: dict[str, str | bytes] = {}
    applied_cuts: list[dict] = []
    next_index = 1

    for source in rendered_sources:
        relative_out = _relative_output(source)
        try:
            redacted, applied = apply_redactions(
                source_texts[relative_out],
                cuts_by_file[relative_out],
                start_index=next_index,
            )
        except RedactionError as exc:
            raise PrepareError(str(exc)) from exc
        files[relative_out] = redacted
        for item in applied:
            applied_cuts.append(
                {
                    "id": item["id"],
                    "fichier": relative_out,
                    "raison": item["raison"],
                }
            )
        next_index += len(applied)

    files.update(resource_bytes)
    if result_relative is not None and result_bytes is not None:
        files[result_relative] = result_bytes

    metadata = {
        "titre": payload["titre"],
        "date": payload["date"],
        "presentation": payload["presentation"],
        "statut": payload["statut"],
    }
    try:
        files["README.md"] = render_article_readme(
            metadata,
            rendered_sources,
            applied_cuts,
            ressources=rendered_resources,
            resultat=rendered_result,
        )
    except ValueError as exc:
        raise PrepareError(str(exc)) from exc

    return files


def _write_atomically(out_dir: Path, files: dict[str, str | bytes]) -> None:
    out_dir = Path(out_dir)
    parent = out_dir.parent
    parent.mkdir(parents=True, exist_ok=True)

    tmp_dir = Path(tempfile.mkdtemp(prefix=".traces-prepare-", dir=parent))
    try:
        for relative, content in files.items():
            destination = tmp_dir / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                destination.write_bytes(content)
            else:
                destination.write_text(content, encoding="utf-8")
        if out_dir.exists():
            shutil.rmtree(out_dir)
        tmp_dir.replace(out_dir)
    except Exception:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise
