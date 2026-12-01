# P3-A · Chapitres 4 à 8

Base P2-FINAL `837601bade11efc176ac83264e882839debce030`, branche de publication `codex/pilote-p0-p2`. Python 3.12.14, Gradio 6.32.0, Playwright 1.65.2, Chromium 156.0.8078.79, axe 4.14.1, Linux Debian 13. Dépôt initial propre, accès en écriture confirmé, 6,9 Go disponibles.

| Chapitre | Production | Vérification |
|---|---|---|
| 4 | Deux événements indépendants et une sortie partagée | Double, carré, négatif, hors limite |
| 5 | Chaîne de validation, succès et échec | Brouillon, résultat inchangé après erreur, reprise |
| 6 | Deux onglets et colonnes responsives | Mobile, conversion, changement d’onglet sans effacement |
| 7 | État par session | Deux contextes indépendants et remise à zéro |
| 8 | CSS ciblé sur un composant | Contour calculé, focus et activation clavier |

- `CAPTURES_WEB=/tmp/academy-p3a-verified CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest -v` a donné **146 réussites, 0 échec, 0 ignoré**. [Journal](pytest.log)
- Les cinq applications ont été lancées et vérifiées via navigateur, avec fermeture du processus. Les huit doctests des corrections passent. Les quiz couvrent trois réponses distinctes et une réponse correcte expliquée.
- Les trois premiers chapitres sont comparés pixel par pixel à P2-FINAL, en clair à 1440 × 900, sombre à 1024 × 768 et projection à 390 × 844. Les 10 pages ont été vérifiées dans les neuf combinaisons restantes de la matrice trois thèmes × trois tailles. Les contrôles incluent axe, focus, console, navigation, impression, progression et requêtes hors boucle locale.
- Les sources officielles Gradio taguées `gradio@6.32.0` ont répondu HTTP 200 pour Blocks, événements, State, Row, Column, Tabs, Group, thèmes, Number, Textbox, Markdown, Button et Error. Les liens source/version sont dans les chapitres. `pip check` et `npm audit` ne signalent aucun problème.
- Trois anomalies Gradio détectées et corrigées : affichage d’erreur dans une sortie inline à la place du toast avec boutons imbriqués, contraste de l’onglet actif, identifiant du panneau appliqué à Column après duplications constatées avec Group.
- [État sombre](chapitre-7-sombre-1024x768.png) · [Disposition en projection](chapitre-6-projection-390x844.png) · [Laboratoire disposition](gradio-layout.png) · [Laboratoire thème](gradio-theme.png)

La comparaison visuelle utilise l’historique Git de la référence. L’archive permet d’exécuter les applications après installation, tandis que la comparaison P2 s’effectue depuis le dépôt. Le contrôle automatique ne remplace pas une revue sur vidéoprojecteur ou lecteur d’écran.
