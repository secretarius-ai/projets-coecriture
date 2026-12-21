"""Application déterministe des coupes déclarées."""

from __future__ import annotations


class RedactionError(ValueError):
    """Erreur de coupe : passage introuvable, ambigu, ou raison invalide."""


def apply_redactions(
    text: str,
    cuts: list[dict],
    start_index: int = 1,
) -> tuple[str, list[dict]]:
    """Remplace chaque passage exact par un marqueur numéroté.

    Les coupes sont appliquées dans l'ordre fourni. La fonction est
    déterministe et sans effet de bord.
    """
    redacted = text
    applied: list[dict] = []

    for offset, cut in enumerate(cuts):
        passage = cut.get("passage")
        raison = cut.get("raison")
        if not isinstance(raison, str) or raison.strip() == "":
            raise RedactionError("La raison de la coupe est vide.")
        if not isinstance(passage, str) or passage == "":
            raise RedactionError("Le passage à couper est introuvable dans le texte.")

        occurrences = redacted.count(passage)
        if occurrences == 0:
            raise RedactionError(f"Passage introuvable dans le texte : {passage!r}.")
        if occurrences > 1:
            raise RedactionError(f"Passage ambigu, présent plus d'une fois : {passage!r}.")

        cut_id = start_index + offset
        marker = f"[COUPÉ #{cut_id} — {raison}]"
        redacted = redacted.replace(passage, marker, 1)
        applied.append(
            {
                "id": cut_id,
                "passage": passage,
                "raison": raison,
                "marqueur": marker,
            }
        )

    return redacted, applied
