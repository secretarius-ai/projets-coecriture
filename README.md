# traces-coecriture

Ce dépôt applique une démarche d'« écriture à source ouverte » : chaque projet publié est accompagné de ses traces de coécriture, expurgées des seuls passages que l'auteur a explicitement validés comme coupes, puis horodatées. Les ressources binaires et le fichier résultant du même projet sont regroupés avec ces traces.

## Structure d'un projet

Chaque projet publié occupe un dossier `projets-coecriture/<slug>/` :

- un `README.md` propre au projet (présentation, licence, ordre de lecture, ressources, fichier résultant, journal des coupes) ;
- un sous-dossier par source, dans l'ordre de lecture, contenant le fichier Markdown expurgé et sa preuve OpenTimestamps (`.md.ots`) ;
- les ressources éventuelles (PDF, PNG, CSV, JSON, fichiers binaires, etc.), copiées octet par octet et horodatées comme les traces ;
- le fichier résultant du projet, également horodaté.

## Licence des traces

- Textes libres : les traces sont publiées sous licence `CC BY 4.0`.
- Textes payants : les traces restent `Tous droits réservés`. Elles sont lisibles et vérifiables, sans droit de réutilisation.

## Vérification indépendante

Pour contrôler une preuve OpenTimestamps :

```bash
ots verify <fichier>.ots
```

Le contrôle d'intégrité du dépôt s'exécute ainsi :

```bash
python -m traces check projets-coecriture
```

## Projets publiés

Aucun projet n'est publié pour l'instant.
