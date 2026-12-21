"""Tests de la commande prepare."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


def _run_prepare(manifest: Path, out: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(TOOLS) if not existing else f"{TOOLS}{os.pathsep}{existing}"
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "traces",
            "prepare",
            "--manifest",
            str(manifest),
            "--out",
            str(out),
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def _write_sources(base: Path) -> None:
    sources = base / "sources"
    sources.mkdir()
    (sources / "deepseek.md").write_text(
        "Question initiale.\nPassage privé A.\nSuite DeepSeek.\n",
        encoding="utf-8",
    )
    (sources / "scriptor.md").write_text(
        "Relecture.\nPassage privé B.\nConclusion Scriptor.\n",
        encoding="utf-8",
    )


def _manifest_payload() -> dict:
    return {
        "titre": "Née pour compter",
        "date": "2026-10-16",
        "presentation": "Un texte coécrit, publié avec ses traces.",
        "statut": "libre",
        "sources": [
            {
                "dossier": "01-deepseek",
                "fichier": "conversation.md",
                "chemin": "sources/deepseek.md",
                "date_export": "2026-10-10",
            },
            {
                "dossier": "02-scriptor",
                "fichier": "session.md",
                "chemin": "sources/scriptor.md",
                "date_export": "2026-10-12",
            },
        ],
        "coupes": [
            {
                "fichier": "01-deepseek/conversation.md",
                "passage": "Passage privé A.",
                "raison": "donnée personnelle",
            },
            {
                "fichier": "02-scriptor/session.md",
                "passage": "Passage privé B.",
                "raison": "secret professionnel",
            },
        ],
    }


def _write_manifest(base: Path, payload: dict) -> Path:
    path = base / "manifest.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def test_prepare_writes_redacted_sources_and_readme(tmp_path: Path) -> None:
    _write_sources(tmp_path)
    manifest = _write_manifest(tmp_path, _manifest_payload())
    out = tmp_path / "out"

    result = _run_prepare(manifest, out)

    assert result.returncode == 0, result.stderr
    deepseek = (out / "01-deepseek" / "conversation.md").read_text(encoding="utf-8")
    scriptor = (out / "02-scriptor" / "session.md").read_text(encoding="utf-8")
    readme = (out / "README.md").read_text(encoding="utf-8")

    assert "[COUPÉ #1 — donnée personnelle]" in deepseek
    assert "Passage privé A." not in deepseek
    assert "[COUPÉ #2 — secret professionnel]" in scriptor
    assert "Passage privé B." not in scriptor
    assert "Née pour compter" in readme
    assert "CC BY 4.0" in readme
    assert "01-deepseek/conversation.md" in readme
    assert "donnée personnelle" in readme
    assert "secret professionnel" in readme


def _assert_prepare_fails_without_partial_output(
    tmp_path: Path,
    payload: dict,
    *,
    write_sources: bool = True,
) -> None:
    if write_sources:
        _write_sources(tmp_path)
    manifest = _write_manifest(tmp_path, payload)
    out = tmp_path / "out"

    result = _run_prepare(manifest, out)

    assert result.returncode != 0
    assert not out.exists() or not any(out.rglob("*"))


def test_prepare_fails_when_required_field_is_missing(tmp_path: Path) -> None:
    payload = _manifest_payload()
    del payload["titre"]
    _assert_prepare_fails_without_partial_output(tmp_path, payload)


def test_prepare_fails_when_source_file_is_missing(tmp_path: Path) -> None:
    payload = _manifest_payload()
    payload["sources"][0]["chemin"] = "sources/absent.md"
    _assert_prepare_fails_without_partial_output(tmp_path, payload)


def test_prepare_fails_when_status_is_invalid(tmp_path: Path) -> None:
    payload = _manifest_payload()
    payload["statut"] = "inconnu"
    _assert_prepare_fails_without_partial_output(tmp_path, payload)


def test_prepare_fails_when_a_cut_cannot_be_applied(tmp_path: Path) -> None:
    payload = _manifest_payload()
    payload["coupes"][0]["passage"] = "passage introuvable"
    _assert_prepare_fails_without_partial_output(tmp_path, payload)
