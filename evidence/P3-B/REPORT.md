# P3-B · Chapitres 9 à 11

Base `c81d9ee6ee03d9b6d59fb5b52ec3b68e7cc5c333`. [CI Windows/Linux et publication du lot A](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46719251989). [Contrôle public et empreinte du lot A](publication-lot-A.log).

| Chapitre | Production | Vérification |
|---|---|---|
| 9 | Sinus échantillonné avec LinePlot et bilan numérique | Bornes, colonnes, amplitudes, rendu du graphe |
| 10 | Dégradé RVB et masque PNG synthétiques | Comptage pour les seuils 0, 128 et 255, images visibles et légendées |
| 11 | Vraie requête HTTP à un service météo fictif, local | Réussite, 503, JSON invalide, structure inattendue et délai simulé |

Gradio 6.32.0 sous Python 3.12.14. Sources versionnées vérifiées, notamment `components/native_plot.py`, `components/number.py`, `components/image.py` et `components/dropdown.py`. Documentation HTTPX, pandas, NumPy, Pillow et Python 3.12 accessible en HTTPS. Les liens figurent dans les chapitres.

Les tests navigateurs ont conduit à remplacer des curseurs dont les valeurs extrêmes avaient un contraste insuffisant par des champs numériques avec validation serveur, puis à fournir les alternatives textuelles qui donnent un nom aux boutons d’agrandissement des images. Le format PNG conserve les valeurs du masque sans compression avec perte. Le serveur météo ferme son port lors de l’arrêt du laboratoire. Le scénario de délai est reproduit par transport fictif, tandis que réussite, 503 et JSON illisible passent par le serveur HTTP local réel.

[Graphique](gradio-graphique.png) · [Masque](gradio-image.png) · [Réponse REST](gradio-rest.png)

La [recette Linux](pytest.log) multiplateforme côté navigateur a exécuté **182 tests avec 0 échec et 0 ignoré**. Commande : `CAPTURES_WEB=/tmp/academy-p3b-verified CHROMIUM_EXECUTABLE=/usr/bin/chromium .venv/bin/python -m pytest -v`. Le rendu PNG a aussi été revérifié par `pytest -q tests/test_p3_b.py::test_image` après fixation explicite du format. Les trois pages du pilote et leur apparence restent identiques à la référence.
