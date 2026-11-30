# Sources officielles

Consultation le 30 novembre 2026. La version d’exécution de référence est Gradio 6.32.0 sous Python 3.12.14. Les métadonnées PyPI de Gradio indiquent Python ≥ 3.10.

| API ou sujet | Source | Vérification locale |
|---|---|---|
| `Interface`, liaison entre composants et fonction | [Code Gradio 6.32.0](https://github.com/gradio-app/gradio/blob/gradio%406.32.0/gradio/interface.py), [guide de démarrage](https://github.com/gradio-app/gradio/blob/main/guides/01_getting-started/01_quickstart.md) | `formation/01_fondamentaux/app.py`, résultat dans le navigateur |
| `Textbox` et valeurs textuelles | [Code Gradio 6.32.0](https://github.com/gradio-app/gradio/blob/gradio%406.32.0/gradio/components/textbox.py) | Saisies valides, vides et non finies |
| `launch`, hôte et partage | [Code Gradio 6.32.0](https://github.com/gradio-app/gradio/blob/gradio%406.32.0/gradio/blocks.py) | Test sur adresse de boucle locale et arrêt du processus |
| Métadonnées de distribution | [PyPI](https://pypi.org/pypi/gradio/6.32.0/json) | Installation avec Python 3.12 et contrôle `pip check` |
| `venv` | [Python 3.12](https://docs.python.org/3.12/library/venv.html) | Création de `.venv` |
| Playwright et Chromium | [Playwright Python](https://playwright.dev/python/docs/intro) | Interaction avec les formulaires et captures |
| Hébergement statique | [GitHub Pages](https://docs.github.com/en/pages) | Architecture prévue pour des URL relatives |
| NSI | [BO de première](https://www.education.gouv.fr/bo/19/Special1/MENE1901633A.htm), [éduscol](https://eduscol.education.gouv.fr/5823/programmes-et-ressources-en-numerique-et-sciences-informatiques-voie-g) | Correspondances explicites dans les chapitres |
| Albert | [Adresse historique](https://albert.api.etalab.gouv.fr/) | La racine renvoie HTTP 404 via l’outil de consultation. [Documentation interactive](https://albert.api.etalab.gouv.fr/docs) joignable (HTTP 200). Aucun appel à un modèle au P0. |
