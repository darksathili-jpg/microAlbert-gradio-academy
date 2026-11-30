# Matrice pédagogique du pilote

| Chapitre | Production observable et exercices | Preuves d’exécution |
|---|---|---|
| 1 — Interface et client-serveur | Annoter la trace chaîne → nombre → résultat, distinguer la page du serveur, calculer un cube, puis formater un carré. Déboguer le passage de la fonction à Gradio. | `test_carre` et `test_lab_carre` couvrent sept parcours navigateur et les cas limites de la logique. `test_corrections[01_fondamentaux-6]` exécute les deux corrections. |
| 2 — Composants et types | Identifier un `float` ou `None`, justifier les bornes, convertir en kelvins, puis choisir Textbox pour une valeur avec unité. Déboguer la chaîne envoyée à Number. | `test_fahrenheit`, `test_temperature_invalide` et `test_lab_conversion` couvrent les calculs, les limites et l’état visible. `test_corrections[02_composants-5]` exécute les deux corrections. |
| 3 — Entrées et sorties multiples | Expliquer l’ordre des entrées et sorties, valider une liste, calculer l’étendue et décomposer un triplet d’extrêmes. Déboguer la permutation de deux sorties. | `test_statistiques`, `test_liste_invalide` et `test_lab_statistiques` couvrent les branches moyenne/médiane et les erreurs. `test_corrections[03_entrees_sorties-6]` exécute les deux corrections. |

Les neuf choix des quiz sont testés, avec retour explicatif et changement de position de la bonne réponse. Les tests de parcours vérifient que les corrections sont repliées au départ. Les snippets affichés proviennent des modules Python exécutés.

## Validation humaine unique

- Tester la démarche avec un enseignant de NSI. Observer où il anticipe correctement les valeurs, distingue les types et explique le trajet des données.
- Relire les exercices, les explications des erreurs et les distracteurs sans avoir ouvert les corrections.
- Examiner les vues P2 en clair, sombre et projection et vérifier la lisibilité sur un vidéoprojecteur physique. Faire un parcours clavier et lecteur d’écran.
- Rendre un verdict sur les trois chapitres et l’identité graphique avant d’autoriser P3.
