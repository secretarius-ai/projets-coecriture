"""Tests du moteur de coupes déclarées."""

from __future__ import annotations

import pytest

from traces.redaction import RedactionError, apply_redactions


def test_apply_multiple_cuts_replaces_passages_with_numbered_markers() -> None:
    text = "Alpha secret-un milieu secret-deux omega."
    cuts = [
        {"passage": "secret-un", "raison": "donnée personnelle"},
        {"passage": "secret-deux", "raison": "secret professionnel"},
    ]

    redacted, applied = apply_redactions(text, cuts)

    assert redacted == (
        "Alpha [COUPÉ #1 — donnée personnelle] milieu "
        "[COUPÉ #2 — secret professionnel] omega."
    )
    assert [item["id"] for item in applied] == [1, 2]
    assert [item["passage"] for item in applied] == ["secret-un", "secret-deux"]
    assert [item["raison"] for item in applied] == [
        "donnée personnelle",
        "secret professionnel",
    ]


def test_apply_redactions_respects_start_index() -> None:
    text = "avant cible après"
    cuts = [{"passage": "cible", "raison": "hors sujet"}]

    redacted, applied = apply_redactions(text, cuts, start_index=4)

    assert redacted == "avant [COUPÉ #4 — hors sujet] après"
    assert applied[0]["id"] == 4


def test_no_cuts_leaves_text_unchanged() -> None:
    text = "Texte intact, sans aucune coupe."

    redacted, applied = apply_redactions(text, [])

    assert redacted == text
    assert applied == []


def test_missing_passage_raises_redaction_error() -> None:
    with pytest.raises(RedactionError, match="introuvable"):
        apply_redactions("Texte sans le passage.", [{"passage": "absent", "raison": "test"}])


def test_ambiguous_passage_raises_redaction_error() -> None:
    with pytest.raises(RedactionError, match="ambigu"):
        apply_redactions(
            "répété puis encore répété",
            [{"passage": "répété", "raison": "doublon"}],
        )


def test_empty_reason_raises_redaction_error() -> None:
    with pytest.raises(RedactionError, match="raison"):
        apply_redactions("passage visible", [{"passage": "passage", "raison": ""}])
