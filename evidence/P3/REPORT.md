# P3 · Recette finale

## Traçabilité

Base P2-FINAL `837601bade11efc176ac83264e882839debce030`. La recette conserve les trois chapitres HTML pilotes et leur feuille de style. Quatre lots publiés successivement après contrôle.

| Lot | Chapitres | Recette |
|---|---|---|
| A | 4–8, construction de l’interface et état | [Rapport](../P3-A/REPORT.md) · [CI et Pages](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46719251989) |
| B | 9–11, graphiques, images et HTTP | [Rapport](../P3-B/REPORT.md) · [CI et Pages](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46720948213) |
| C | 12–16, Albert, conversation, flux, adaptateurs et tutorat | [Rapport](../P3-C/REPORT.md) · [CI et Pages](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46722629624) |
| D | 17–20, fichiers, concurrence, validation et architecture | Ce rapport |

## Objectifs et tests du lot D

| Chapitre | Production observable et défi | Contrôle |
|---|---|---|
| 17 | Valider trois formats depuis des octets et expliquer la durée PCM | Téléversement réel de trois exemples fictifs, formats invalides, taille et troncature |
| 18 | Justifier un budget partagé de concurrence | Deux contextes soumettent des événements distincts, résultat par contexte et activité maximale observée |
| 19 | Tester séparément la validation serveur et la saisie visuelle | Unité absente du catalogue, zéro, borne, NaN, vide et valeurs trop grandes |
| 20 | Séparer calcul, interface et démarrage local | Médiane, étendue, remise à blanc après erreur, import de la fonction métier |

## Repères NSI

Le parcours exploite les fonctions, types de base et types construits, la validation par tests et les interactions client-serveur en Python. Les chapitres 4 à 8 en font un travail de séparation des responsabilités et d’état, les chapitres 9 à 11 mettent en jeu données, calcul et réseau, et les chapitres 17 à 20 mobilisent fichiers, architecture, tests et limites d’exécution. Ces rapprochements illustrent des notions enseignées. Gradio, Albert et Ollama sont des outils du parcours. [Programme officiel de première NSI](https://www.education.gouv.fr/bo/19/Special1/MENE1901633A.htm)

## Portée et limites

- Les vingt chapitres sont consultables en HTML statique. Les quiz exécutent du JavaScript dans le navigateur. Les vingt laboratoires nécessitent Python sur la machine locale, avec dépendances fixées et écoute sur 127.0.0.1.
- L’enseignement d’Albert et d’Ollama comporte un mode reproductible sans réseau distant. Les requêtes réelles facultatives et les performances d’un modèle neuronal dépendent d’un accès et d’une machine configurés. Ils ne font pas partie de cette recette.
- Le test d’accessibilité automatique couvre les cas exercés. Un lecteur d’écran, la projection matérielle, un poste Windows institutionnel avec ses politiques et un navigateur différent restent à contrôler. Les simulations et jeux d’essai utilisent des données fictives.
- La comparaison visuelle P2 s’effectue depuis le dépôt Git, avec la référence disponible localement. Les applications et les pages de cours fonctionnent depuis l’archive après installation.

## Sources et sécurité

- [30 références vérifiées en HTTPS](sources.tsv). Les API Gradio pointent vers le code officiel tagué `gradio@6.32.0`, qui correspond à la version installée.
- `pip check` réussit. `pip-audit --no-deps --disable-pip -r requirements.txt` et `npm audit` ne signalent aucune vulnérabilité connue dans les distributions auditées sur Linux.
- Les saisies Textbox nulles sont couvertes, en plus des chaînes vides. Les chapitres 12 à 16 rejettent de façon explicite la demande nulle. Les chapitres 19 et 20 bornent leur domaine et traitent les saisies absentes ou de type inattendu. [Contrôle ciblé C et D](entrees-nulles.log)
- Le lanceur des laboratoires écoute sur la boucle locale et désactive partage et historique. Les échantillons de test sont fictifs. Le filtre de fichiers de la partie multimodale est complété par des limites et un contrôle de contenu côté serveur, avec expiration des fichiers suivis par Gradio.
- Les versions A, B et C restent disponibles en archives distinctes et l’archive du pilote historique reste générée depuis la référence P2-FINAL. Chaque archive possède un fichier SHA-256. [Archive P3](https://darksathili-jpg.github.io/microAlbert-gradio-academy/telechargements/MicroAlbert-Gradio-Academy-P3.zip) · [SHA-256](https://darksathili-jpg.github.io/microAlbert-gradio-academy/telechargements/MicroAlbert-Gradio-Academy-P3.zip.sha256)

## Résultat de recette

- **285 tests réussis, aucun échec ni test ignoré** sur Linux (Debian 13, Python 3.12.14, Gradio 6.32.0, Playwright 1.65.2 et Chromium 156.0.8078.79). Commande : `CAPTURES_WEB=/tmp/academy-p3-final-captures CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest -v`. [Journal](pytest.log)
- Les vingt serveurs Python ont été démarrés, utilisés dans le navigateur et arrêtés par la recette. Les contrôles de contenu incluent les quiz, la progression, les liens relatifs, la navigation clavier, le rendu des trois thèmes à trois tailles et l’export PDF du chapitre 20.
- **218 contrôles axe**, dont 198 vues du site et 20 laboratoires, sans violation grave ni critique. Les règles à compléter manuellement figurent dans la [synthèse](axe-resultats.txt).
- Le scénario de non-régression compare neuf captures des trois premiers chapitres à la référence P2-FINAL, pixel pour pixel, dans le même navigateur et aux tailles prévues.
- [Chapitre 17 en sombre](chapitre-17-sombre-1024x768.png) · [Chapitre 20 en projection mobile](chapitre-20-projection-390x844.png) · [Laboratoire multimodal](gradio-multimodal.png) · [Laboratoire de concurrence](gradio-file-concurrente.png)
