# traces-coecriture

Ce dépôt applique une démarche d'« écriture à source ouverte » : chaque texte publié est accompagné de ses traces de coécriture, expurgées des seuls passages que l'auteur a explicitement validés comme coupes, puis horodatées.

## Structure d'un texte

Chaque texte publié occupe un dossier `textes/<slug>/` :

- un `README.md` propre au texte (présentation, licence, ordre de lecture, journal des coupes) ;
- un sous-dossier par source, dans l'ordre de lecture, contenant le fichier Markdown expurgé et sa preuve OpenTimestamps (`.md.ots`).

## Licence des traces

- Textes libres : les traces sont publiées sous licence `CC BY 4.0`.
- Textes payants : les traces restent `Tous droits réservés`. Elles sont lisibles et vérifiables, sans droit de réutilisation.

## Vérification indépendante

Pour contrôler une preuve OpenTimestamps :

```bash
ots verify <fichier>.ots
```

## Textes publiés

Aucun texte n'est publié pour l'instant.
