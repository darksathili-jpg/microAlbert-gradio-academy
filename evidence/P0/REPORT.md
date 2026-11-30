# P0 · Première exécution — PASS

Révision du code vérifié **34ce873**. Base du kit `85df22c`. Branche `codex/pilote-p0-p2`. Dépôt distant vide confirmé par GitHub et `git ls-remote origin`. Dossier local inscriptible, 7,5 Go libres au préflight. Le premier accès au proxy depuis le bac à sable a échoué. Les téléchargements et le serveur de test ont fonctionné avec l’autorisation réseau du terminal.

Linux Debian 13, Python 3.12.14, Gradio 6.32.0, pytest 9.2.0, Playwright 1.65.2 et Chromium 156.0.8078.79. Windows à vérifier.

- `python -m venv .venv-reproduction`, puis `.venv-reproduction/bin/python -m pip install -r requirements-dev.txt` et `pip check` ont réussi dans un environnement vierge. La suite y a également donné **11 réussites, 0 échec, 0 ignoré**.
- `CAPTURES_P0=evidence/P0 CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest -v` a donné [11 réussites](pytest.log), dont le parcours réel du carré. Entrées testées dans Chromium : 5, -3, 0, 2,5, vide, NaN, xyz. Le test vérifie la fermeture du port.
- [Capture du résultat 25.0](carre-5.png).
- [Matrice des sources](../../docs/technical/sources.md), [statuts HTTP](sources-http.log) et [décision d’architecture](../../docs/technical/architecture.md).
- `python -m pip_audit --no-deps --disable-pip -r requirements.txt -f json` n’a trouvé aucune vulnérabilité connue dans les distributions Linux auditées. [Résultat](dependency-audit.json).

Changements : exemple Gradio, validation numérique, verrous, installation POSIX/Windows et recette locale.
