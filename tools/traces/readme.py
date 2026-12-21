"""Génération du README.md associé à un texte publié."""

from __future__ import annotations


def render_article_readme(
    metadata: dict,
    sources: list[dict],
    applied_cuts: list[dict],
) -> str:
    """Produit le README Markdown d'un texte à partir de ses métadonnées."""
    statut = metadata.get("statut")
    if statut == "libre":
        licence = (
            "Les traces de ce texte sont publiées sous licence CC BY 4.0."
        )
    elif statut == "payant":
        licence = (
            "Tous droits réservés. Les traces sont lisibles et vérifiables, "
            "mais non réutilisables."
        )
    else:
        raise ValueError(
            f"Statut invalide : {statut!r}. Valeurs acceptées : 'libre' ou 'payant'."
        )

    titre = metadata.get("titre", "")
    date = metadata.get("date", "")
    presentation = metadata.get("presentation", "")

    lines = [
        f"# {titre}",
        "",
        f"Date : {date}",
        "",
        "## Présentation",
        "",
        presentation,
        "",
        "## Licence",
        "",
        licence,
        "",
        "## Ordre de lecture",
        "",
    ]

    for index, source in enumerate(sources, start=1):
        dossier = source.get("dossier", "")
        fichier = source.get("fichier", "")
        date_export = source.get("date_export", "")
        label = f"{dossier}/{fichier}" if fichier else str(dossier)
        lines.append(f"{index}. `{label}` — export du {date_export}")

    lines.extend(
        [
            "",
            "## Vérification",
            "",
            "Pour contrôler une preuve OpenTimestamps :",
            "",
            "```bash",
            "ots verify <fichier>.ots",
            "```",
            "",
            "## Journal des coupes",
            "",
        ]
    )

    if not applied_cuts:
        lines.append("Aucune coupe déclarée.")
    else:
        lines.extend(
            [
                "| N° | Fichier | Raison |",
                "| --- | --- | --- |",
            ]
        )
        for cut in applied_cuts:
            lines.append(
                f"| {cut.get('id', '')} | {cut.get('fichier', '')} | {cut.get('raison', '')} |"
            )

    lines.append("")
    return "\n".join(lines)
