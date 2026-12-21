"""Tests du générateur de README par texte."""

from __future__ import annotations

import pytest

from traces.readme import render_article_readme

METADATA_LIBRE = {
    "titre": "Née pour compter",
    "date": "2026-10-16",
    "presentation": "Un texte coécrit, publié avec ses traces.",
    "statut": "libre",
}

METADATA_PAYANT = {
    "titre": "Texte sous droits",
    "date": "2026-11-24",
    "presentation": "Un texte payant dont les traces restent vérifiables.",
    "statut": "payant",
}

SOURCES = [
    {
        "dossier": "01-deepseek",
        "fichier": "conversation.md",
        "date_export": "2026-10-10",
    },
    {
        "dossier": "02-scriptor",
        "fichier": "session.md",
        "date_export": "2026-10-12",
    },
]

CUTS = [
    {
        "id": 1,
        "fichier": "01-deepseek/conversation.md",
        "raison": "donnée personnelle",
    },
    {
        "id": 2,
        "fichier": "02-scriptor/session.md",
        "raison": "secret professionnel",
    },
]


def test_libre_status_mentions_cc_by_license() -> None:
    readme = render_article_readme(METADATA_LIBRE, SOURCES, CUTS)

    assert "CC BY 4.0" in readme
    assert "Licence" in readme or "licence" in readme


def test_payant_status_mentions_all_rights_reserved() -> None:
    readme = render_article_readme(METADATA_PAYANT, SOURCES, CUTS)

    assert "Tous droits réservés" in readme
    assert "lisible" in readme.lower()
    assert "vérifiable" in readme.lower()
    assert "réutilis" in readme.lower()


def test_invalid_status_raises_value_error() -> None:
    metadata = {**METADATA_LIBRE, "statut": "inconnu"}

    with pytest.raises(ValueError):
        render_article_readme(metadata, SOURCES, CUTS)


def test_readme_contains_title_date_presentation_sources_verify_and_cut_log() -> None:
    readme = render_article_readme(METADATA_LIBRE, SOURCES, CUTS)

    assert "Née pour compter" in readme
    assert "2026-10-16" in readme
    assert "Un texte coécrit, publié avec ses traces." in readme
    assert "1." in readme
    assert "01-deepseek" in readme
    assert "2026-10-10" in readme
    assert "2." in readme
    assert "02-scriptor" in readme
    assert "2026-10-12" in readme
    assert "ots verify" in readme
    assert "N°" in readme
    assert "Fichier" in readme
    assert "Raison" in readme
    assert "donnée personnelle" in readme
    assert "secret professionnel" in readme
    assert "01-deepseek/conversation.md" in readme
    assert "02-scriptor/session.md" in readme


def test_empty_cut_log_states_no_declared_cuts() -> None:
    readme = render_article_readme(METADATA_LIBRE, SOURCES, [])

    assert "Aucune coupe déclarée" in readme


RESSOURCES = [
    {
        "dossier": "ressources",
        "fichier": "annexe.pdf",
    },
    {
        "dossier": "ressources",
        "fichier": "schema.png",
    },
]

RESULTAT = {
    "dossier": "resultat",
    "fichier": "texte.md",
}


def test_readme_without_resources_keeps_legacy_signature() -> None:
    readme = render_article_readme(METADATA_LIBRE, SOURCES, CUTS)

    assert "01-deepseek/conversation.md" in readme
    assert "ots verify" in readme
    assert "Aucune coupe" not in readme


def test_readme_lists_traces_resources_result_and_verify_commands() -> None:
    readme = render_article_readme(
        METADATA_LIBRE,
        SOURCES,
        CUTS,
        ressources=RESSOURCES,
        resultat=RESULTAT,
    )

    assert "01-deepseek/conversation.md" in readme
    assert "02-scriptor/session.md" in readme
    assert "ressources/annexe.pdf" in readme
    assert "ressources/schema.png" in readme
    assert "resultat/texte.md" in readme
    assert "ots verify 01-deepseek/conversation.md.ots" in readme
    assert "ots verify 02-scriptor/session.md.ots" in readme
    assert "ots verify ressources/annexe.pdf.ots" in readme
    assert "ots verify ressources/schema.png.ots" in readme
    assert "ots verify resultat/texte.md.ots" in readme
    assert "donnée personnelle" in readme
