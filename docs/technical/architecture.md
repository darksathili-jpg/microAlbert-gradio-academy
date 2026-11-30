# Décision d’architecture

Le parcours est un ensemble de pages statiques dans `docs/`. Liens relatifs, scripts classiques et styles locaux permettent de servir le dossier sous un sous-chemin GitHub Pages et de l’ouvrir depuis un disque. Les réglages du site restent dans le stockage local du navigateur lorsqu’il est disponible.

Chaque laboratoire est un module Python dans `formation/`. La logique de calcul et la validation sont importables séparément de Gradio. Le point d’entrée lance Gradio sur `127.0.0.1`, avec partage et télémétrie désactivés. Le navigateur envoie la saisie à ce serveur local. GitHub Pages héberge les explications statiques. Les laboratoires exigent Python et les dépendances installées au préalable.

La recette démarre les applications sur des ports éphémères, pilote Chromium et vérifie la fermeture des ports. Python 3.12 sert de référence pour le verrou. Les dépendances de test sont installées en complément du verrou d’exécution.
