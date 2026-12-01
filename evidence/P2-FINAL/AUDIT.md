# Audit du pilote P2-FINAL

## Périmètre

Relecture et exécution depuis une nouvelle copie du dépôt. Référence pédagogique et graphique : commit historique `9b207b7cfb583b376fb7814dc315b1b835f8c1f3`, grille P2 et [direction artistique](../../DESIGN_SYSTEM.md). L’audit porte sur trois chapitres et trois laboratoires, sans extension à P3.

## Pédagogie et autonomie

| Point observé | Constat et correction | Vérification possible en autonomie |
|---|---|---|
| Accès au code depuis la fiche en ligne | Les instructions commençaient après extraction, sans expliquer comment obtenir les fichiers. Ajout du téléchargement des sources, du dossier attendu et de deux diagnostics d’installation. | Retrouver `requirements.txt`, créer `.venv`, démarrer le module depuis le bon dossier. |
| Chapitre 1, rappel et séparation client/serveur | Le trajet des données était décrit, mais la construction de l’interface et la soumission méritaient d’être distinguées. Ajout d’une trace expliquée, d’un ordre de travail et d’un critère d’autoévaluation. | Prédire le type reçu, appeler la fonction seule, brancher le callback, puis vérifier un nombre négatif et une entrée invalide. |
| Chapitre 2, types et validation | Confusion possible entre champ vide, zéro, validation du domaine et format d’affichage. La correction précise également le choix de sortie et le raccordement. | Comparer les retours du callback pour zéro et une case vide, puis justifier le passage de Number à Textbox pour une valeur avec unité. |
| Chapitre 3, entrées et sorties multiples | Les corrections Python existaient, mais l’adaptation du nombre d’entrées et des sorties était implicite. Ajout du contrat d’ordre, du raccordement des deux corrections et d’une consigne de vérification des résultats périmés. | Prédire le résultat pour trois valeurs distinctes, permuter volontairement deux sorties, puis soumettre une entrée invalide et vérifier leur remise à blanc. |

Chaque chapitre propose objectifs, modèle mental, code exécutable, trace, manipulation, deux exercices, correction repliée, scénario de débogage et quiz commenté. Ces éléments permettent un parcours guidé sans formateur pour le public ayant les prérequis Python indiqués. L’efficacité en situation d’enseignement reste à évaluer avec la [grille de validation](../P2/PEDAGOGIE.md).

## Technique et publication

- La progression pouvait annoncer un enregistrement malgré un échec du stockage du navigateur. Le message reflète désormais l’échec et le bouton reste utilisable. Un test force l’erreur de stockage et vérifie aussi la réinitialisation.
- La publication via Actions dépend de la réussite des recettes Linux et Windows. Seule la branche pilote peut déployer. Le site statique comprend les cinq pages et leurs ressources locales. Le ZIP et son empreinte sont produits depuis le commit de déploiement.
- La matrice historique a été exécutée sur des runners GitHub Actions Windows et Linux ([exécution de référence](https://github.com/darksathili-jpg/microAlbert-gradio-academy/actions/runs/46583397182)). Elle exerce l’installation Python, Chromium et le lancement des trois serveurs. PowerShell 5.1 sur un poste institutionnel et les restrictions éventuelles du proxy ou de l’antivirus restent hors du périmètre de ces runners.
- Les laboratoires exigent un Python local. L’activation GitHub Pages et le serveur statique ne lancent aucun code Python.

## Graphisme et accessibilité

Comparaison avec la direction artistique écrite et les captures P1/P2. Palette encre, papier et jaune, contours, diagramme, typographie système et thèmes sont conservés. Le contenu ajouté reprend les composants existants. Revue sur 1440 × 900, 1024 × 768 et 390 × 844, avec contrôles clavier, débordement et axe. La fidélité porte sur la direction proposée dans le kit. Aucun portrait ou référentiel de marque officiel n’a été fourni. Le vidéoprojecteur physique et la navigation avec lecteur d’écran demandent encore une revue humaine.

## Preuves de la nouvelle recette

- Linux Debian 13, Python 3.12.14, Gradio 6.32.0, Playwright 1.65.2 et Chromium système. Exécution de `npm ci`, `python -m pip install -r requirements-dev.txt` puis `CAPTURES_WEB=/tmp/academy-final-captures CHROMIUM_EXECUTABLE=/usr/bin/chromium python -m pytest -v` dans le virtualenv. **91 réussites, 0 échec, 0 ignoré**. [Journal](pytest-linux.log)
- **48 audits axe, 0 violation détectée** sur la sélection WCAG 2 A/AA et WCAG 2.1 A/AA. [Synthèse](axe-resultats.txt)
- [Fiche laboratoire](lab-clair-1440x900.png) · [Chapitre 2, sombre](chapitre-2-sombre-1024x768.png) · [Chapitre 3, projection sur mobile](chapitre-3-projection-390x844.png) · [Laboratoire Gradio](gradio-statistiques.png)

Le premier déploiement public a révélé une requête implicite de Chromium vers `/favicon.ico` à la racine du domaine, avec un retour 404. L’icône reprend le monogramme µA et la palette du site. Sa référence est relative au projet, et le contrôle des liens inclut désormais cette ressource.
