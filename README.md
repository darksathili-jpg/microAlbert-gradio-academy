# MicroAlbert Gradio Academy

Parcours pour enseignants de NSI connaissant Python. Le cahier de production et le périmètre du pilote sont décrits dans [le cahier des charges](CAHIER_DES_CHARGES.md).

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

Ouvrez l’adresse locale affichée dans le terminal. Windows reste à vérifier.

## Recette P0

```sh
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m playwright install chromium
npm ci
.venv/bin/python -m pytest -v
```

Sous Windows, utilisez `.\.venv\Scripts\python.exe` pour les commandes Python. Pour utiliser un Chromium déjà installé, définissez `CHROMIUM_EXECUTABLE` sur son chemin.

[Sources](docs/technical/sources.md) · [Architecture](docs/technical/architecture.md) · [Preuves P0](evidence/P0/REPORT.md)

## Pilote

Ouvrez [l’accueil du parcours](docs/index.html) dans un navigateur local. Si le navigateur restreint les liens `file://` ou le stockage sur disque, servez le dossier pour conserver un même emplacement de stockage entre chapitres.

```sh
.venv/bin/python -m http.server 8760 --bind 127.0.0.1 --directory docs
```

Ouvrez http://127.0.0.1:8760. Les fiches donnent la commande propre à chaque laboratoire Python. Les pages, styles et quiz sont locaux. Les liens vers les sources officielles demandent une connexion.

[Maquettes et mesures P1](evidence/P1/REPORT.md) · [Recette du pilote P2](evidence/P2/REPORT.md)
