# MicroAlbert Gradio Academy

Parcours pour enseignants de NSI connaissant Python. Le parcours P3 comprend vingt chapitres et vingt laboratoires, de la première interface à un mini-projet d’architecture. Le [cahier des charges](CAHIER_DES_CHARGES.md) précise le public et la séparation entre le site et les applications Python.

## Installation et premier laboratoire

Python 3.12. L’installation initiale des dépendances demande un accès à PyPI. Arrêtez chaque laboratoire avec Ctrl+C dans le terminal.

### POSIX

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m formation.01_fondamentaux.app
```

### Windows PowerShell 5.1

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m formation.01_fondamentaux.app
```

Ouvrez l’adresse locale affichée dans le terminal. Les installations et laboratoires sont vérifiés sur les runners GitHub Actions Windows et Linux.

## Recette automatisée

```sh
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m playwright install chromium
npm ci
.venv/bin/python -m pytest -v
```

Sous Windows, utilisez `.\.venv\Scripts\python.exe` pour les commandes Python. Pour utiliser un Chromium déjà installé, définissez `CHROMIUM_EXECUTABLE` sur son chemin.

[Sources](docs/technical/sources.md) · [Architecture](docs/technical/architecture.md) · [Preuves P0](evidence/P0/REPORT.md)

## Formation complète

Ouvrez [la formation sur GitHub Pages](https://darksathili-jpg.github.io/microAlbert-gradio-academy/) ou [l’accueil du parcours](docs/index.html) dans un navigateur local. Si le navigateur restreint les liens `file://` ou le stockage sur disque, servez le dossier pour conserver un même emplacement de stockage entre chapitres.

```sh
.venv/bin/python -m http.server 8760 --bind 127.0.0.1 --directory docs
```

Ouvrez http://127.0.0.1:8760. Les fiches donnent la commande propre à chaque laboratoire Python. Les pages, styles et quiz sont locaux. Les liens vers les sources officielles demandent une connexion.

[Maquettes et mesures P1](evidence/P1/REPORT.md) · [Recette du pilote P2](evidence/P2/REPORT.md)

### Code des laboratoires et des corrections

Les chapitres 4 à 20 se lancent avec la même commande Python suivie de `-m formation.p3.cNN`, où `NN` est le numéro sur deux chiffres. Les modules `formation/p3/corrections_a.py` à `corrections_d.py` contiennent les corrections exécutables complémentaires. La [fiche des laboratoires](docs/lab.html) donne les commandes par système. Les annexes Albert et Ollama expliquent leurs modes réels facultatifs. Les essais reproductibles utilisent des transports de test.

La recette complète, y compris les comparaisons P2-FINAL, se lance depuis un clone Git avec l’historique disponible. Le ZIP contient les exercices et s’utilise après installation, sans Git pour la formation et les laboratoires. Si vous lancez les tests depuis le ZIP, ajoutez `--ignore=tests/test_visuel_pilote.py` à la commande de recette.

[Recette finale P3](evidence/P3/REPORT.md) · [Archive P3](https://darksathili-jpg.github.io/microAlbert-gradio-academy/telechargements/MicroAlbert-Gradio-Academy-P3.zip) · [SHA-256](https://darksathili-jpg.github.io/microAlbert-gradio-academy/telechargements/MicroAlbert-Gradio-Academy-P3.zip.sha256)
