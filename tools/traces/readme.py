"""Génération du README.md associé à un texte publié."""

from __future__ import annotations


def _entry_label(entry: dict) -> str:
    dossier = entry.get("dossier", "")
    fichier = entry.get("fichier", "")
    if dossier and fichier:
        return f"{dossier}/{fichier}"
    return str(fichier or dossier)


def render_article_readme(
    metadata: dict,
    sources: list[dict],
    applied_cuts: list[dict],
    ressources: list[dict] | None = None,
    resultat: dict | None = None,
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
    ressources = list(ressources or [])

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
        date_export = source.get("date_export", "")
        label = _entry_label(source)
        lines.append(f"{index}. `{label}` — export du {date_export}")

    if ressources:
        lines.extend(
            [
                "",
                "## Ressources",
                "",
            ]
        )
        for ressource in ressources:
            lines.append(f"- `{_entry_label(ressource)}`")

    if resultat:
        lines.extend(
            [
                "",
                "## Fichier résultant",
                "",
                f"- `{_entry_label(resultat)}`",
            ]
        )

    verify_targets = [_entry_label(source) for source in sources]
    verify_targets.extend(_entry_label(ressource) for ressource in ressources)
    if resultat:
        verify_targets.append(_entry_label(resultat))

    lines.extend(
        [
            "",
            "## Vérification",
            "",
            "Pour contrôler une preuve OpenTimestamps :",
            "",
            "```bash",
        ]
    )
    if verify_targets:
        for label in verify_targets:
            lines.append(f"ots verify {label}.ots")
    else:
        lines.append("ots verify <fichier>.ots")
    lines.extend(
        [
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
