# P1 · Système graphique — PASS

Révision des écrans **66b6a33**, branche `codex/pilote-p0-p2`. Chromium 156.0.8078.79, Playwright 1.65.2 et axe-core 4.14.1, Linux Debian 13. Préflight Git, droits d’écriture, versions et espace vérifiés, 6,4 Go disponibles.

`npm ci`, puis `CAPTURES_WEB=evidence/P1 CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest tests/test_web.py -v`. [Journal](pytest.log).

- **27 réussites, 0 échec, 0 ignoré** pour accueil, chapitre de référence et fiche laboratoire en clair, sombre et vidéoprojecteur, aux tailles 1440×900, 1024×768 et 390×844. Contrôle du focus et de l’activation du lien d’évitement, du débordement horizontal et des erreurs console. Chaque PNG est associé à un JSON axe.
- **0 violation axe** sur la sélection WCAG 2.0/2.1 A/AA. Axe signale `aria-prohibited-attr` comme nécessitant une vérification manuelle. Les [ratios de contraste](contrastes.csv) des paires de couleurs du système dépassent 4,5:1.
- Revue de l’accueil sur grand écran, du chapitre sombre sur écran intermédiaire et de la fiche laboratoire en projection sur mobile. Les premières captures montraient le lien d’évitement encore focalisé sur le titre du site. La recette vérifie désormais son activation et restitue le haut de page avant la capture.

[Accueil clair 1440×900](index-clair-1440x900.png) · [Chapitre sombre 1024×768](chapitre-1-sombre-1024x768.png) · [Laboratoire projection 390×844](lab-projection-390x844.png)

L’ouverture `file://` est bloquée par la politique Chromium de cet environnement ([premier essai](file-access.log)). La recette P1 utilise une adresse HTTP de boucle locale et bloque les requêtes vers l’extérieur. Le P0 fournit l’état initial du laboratoire Gradio. Les captures P1 servent de référence avant l’intégration des contenus P2.

Changements : maquettes, palette et police système, schéma original du trajet des données, navigation clavier et thèmes. Aucun portrait officiel n’était fourni. Lecture sur vidéoprojecteur physique et revue de l’accessibilité avec technologies d’assistance à effectuer lors de la validation humaine.
