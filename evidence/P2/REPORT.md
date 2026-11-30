# P2 · Pilote prêt pour validation humaine

**Verdict technique PASS. Validation pédagogique et graphique humaine en attente.** Révision du code vérifié **155a0db9c3613b075d2b225b8ccf0d6ae94b0d8a**, branche `codex/pilote-p0-p2`. Au préflight, branche propre, répertoires inscriptibles et 6,4 Go libres. Linux Debian 13, Python 3.12.14, Gradio 6.32.0, pytest 9.2.0, Playwright 1.65.2, Chromium 156.0.8078.79, axe-core 4.14.1 et Node 24.22.3.

## Résultats

- **90 tests réussis, 0 échec, 0 ignoré** dans une extraction de la révision Git, avec l’environnement Python recréé depuis le verrou P0. La commande depuis la racine était `CAPTURES_WEB=evidence/P2 CHROMIUM_EXECUTABLE=/usr/bin/chromium python -m pytest -v`. [Journal](pytest.log)
- Les trois applications Python ont été démarrées sur des ports éphémères. Chromium a exercé **16 parcours de saisie** au total. Le port est contrôlé après l’arrêt de chaque processus. [Carré de 5](gradio-carre.png) · [100 °C convertis](gradio-conversion.png) · [Médiane de 2, 4 et 9](gradio-statistiques.png)
- Les trois chapitres incluent deux exercices chacun, leurs corrections séparées, un scénario de débogage et un quiz. Les six corrections ont exécuté **17 doctests**. Le test du parcours a exercé les neuf réponses de quiz, la recherche sans accents, le changement de thème, le marquage et la remise à zéro de la progression. [Matrice pédagogique](PEDAGOGIE.md)
- **16 destinations internes ou ressources uniques** et tous leurs fragments vérifiés. **0 erreur console inattendue** sur les pages et laboratoires inspectés. Contrôle du style d’impression du chapitre 1.
- **48 audits axe**, dont 45 vues du site et 3 laboratoires, avec **0 violation détectée** dans le périmètre WCAG 2.0/2.1 A/AA. La première recette a signalé le contraste des boutons et liens par défaut de Gradio. Le thème applique un bouton encre sur jaune et les liens accessoires sont retirés. [Avant](labs-avant-correction.log) · [Après](labs-apres-correction.log) · [JSON axe du laboratoire](gradio-statistiques.json)
- Les 45 vues combinent cinq écrans, trois thèmes et trois tailles. Contrôles de débordement horizontal et du lien d’évitement. La revue d’images a notamment couvert le chapitre sombre sur écran intermédiaire et la lecture du chapitre 3 en projection sur mobile. [Accueil clair](index-clair-1440x900.png) · [Chapitre 1 avant contenu](../P1/chapitre-1-sombre-1024x768.png) · [Chapitre 1 final](chapitre-1-sombre-1024x768.png) · [Chapitre 3 sur mobile](chapitre-3-projection-390x844.png)
- Les [sources versionnées](../../docs/technical/sources.md) des composants et du thème renvoient [HTTP 200](sources-http.log). L’[audit npm](npm-audit.json) signale zéro vulnérabilité connue. Le [scan ciblé de secrets](secret-scan.log) ne trouve aucun motif recherché dans les fichiers de code suivis.

## Limites et livraison

Le test de fonctionnement sans service distant sert les ressources sur HTTP de boucle locale et contrôle les demandes externes du navigateur. La politique du Chromium fourni bloque `file://`, comme le montre le [journal P1](../P1/file-access.log). L’ouverture directe depuis le disque reste à vérifier dans un navigateur qui l’autorise. L’installation initiale des dépendances Python et des outils de test exige un accès à leurs registres.

Le verdict porte sur Linux et Chromium. Le workflow Linux/Windows figure dans le dossier `.github` et son exécution distante reste à vérifier. L’audit axe comporte un point manuel `aria-prohibited-attr` sur les pages et les tests automatiques ne valent pas audit complet. La restitution physique sur vidéoprojecteur et le parcours avec technologies d’assistance relèvent de la validation humaine.

L’archive locale contient les pages, les modules, les tests et les preuves. Le dépôt GitHub cible est public et vide. La licence proposée dans le kit reste à confirmer avant publication. Le pilote reste sur la branche locale pendant la revue.

Changements P2 : contenus des chapitres 1 à 3, laboratoires de conversion et de statistiques, six corrections, quiz, thème contrasté des formulaires Gradio et recette du site.
