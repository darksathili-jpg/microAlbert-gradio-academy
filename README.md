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
.venv/bin/python -m pytest -v
```

Sous Windows, utilisez `.\.venv\Scripts\python.exe` pour les trois commandes. Pour utiliser un Chromium déjà installé, définissez `CHROMIUM_EXECUTABLE` sur son chemin.

[Sources](docs/technical/sources.md) · [Architecture](docs/technical/architecture.md) · [Preuves P0](evidence/P0/REPORT.md)
