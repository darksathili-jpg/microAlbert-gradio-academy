from pathlib import Path
from html import escape

from chapitres import CHAPITRES
from p3_a import CHAPITRES_A
from p3_b import CHAPITRES_B
from p3_c import CHAPITRES_C
from p3_d import CHAPITRES_D

SUITE = CHAPITRES_A + CHAPITRES_B + CHAPITRES_C + CHAPITRES_D

docs = Path("docs")

def page(fichier, titre, contenu):
    texte = f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titre} · MicroAlbert Gradio Academy</title>
  <link rel="stylesheet" href="assets/style.css">
  <link rel="icon" type="image/png" href="assets/favicon.png">
  <script defer src="assets/site.js"></script>
</head>
<body>
  <a class="skip" href="#contenu">Aller au contenu</a>
  <header><div class="shell bar">
    <a class="brand" href="index.html"><span class="mark" aria-hidden="true">µA</span> MicroAlbert Gradio Academy</a>
    <nav aria-label="Navigation principale"><a href="index.html#chapitres">Chapitres</a><a href="lab.html">Laboratoires</a></nav>
    <label class="theme" for="theme">Affichage
      <select id="theme"><option value="clair">Clair</option><option value="sombre">Sombre</option><option value="projection">Vidéoprojecteur</option></select>
    </label>
  </div></header>
  <main class="shell" id="contenu" tabindex="-1">
{contenu}
  </main>
  <footer><div class="shell">MicroAlbert Gradio Academy · Pilote NSI</div></footer>
</body>
</html>
"""
    lignes = (ligne.rstrip() for ligne in texte.splitlines())
    (docs / fichier).write_text("\n".join(lignes) + "\n", encoding="utf-8", newline="\n")

def code(texte):
    return '<pre tabindex="0" aria-label="Extrait de code"><code>' + escape(texte.strip()) + '</code></pre>'

noms = ["Le carré d’un nombre", "Composants et types", "Statistiques d’une liste"]
descriptions = [
    "Suivez une saisie du navigateur jusqu’au calcul Python, puis observez la réponse.",
    "Convertissez des Celsius en Fahrenheit et validez la valeur reçue.",
    "Distribuez un résultat Python entre plusieurs composants Gradio.",
]
noms += [c["titre"] for c in SUITE]
descriptions += [c["resume"] for c in SUITE]
fichiers = [f"chapitre-{i}.html" for i in range(1, len(noms) + 1)]
cartes = "".join(
    f'<article class="card"><h3>{nom}</h3><p>{description}</p><a href="{fichier}">Lire le chapitre {i}</a></article>'
    for i, (nom, description, fichier) in enumerate(zip(noms, descriptions, fichiers), 1)
)

page("index.html", "Accueil", f"""
    <section class="hero">
      <div>
        <p class="eyebrow">Parcours enseignant · Première NSI</p>
        <h1>De Python<br>à Gradio<span aria-hidden="true">.</span></h1>
        <p class="lead">Construisez des applications locales et suivez le trajet des données, du formulaire à la fonction Python.</p>
        <p><a class="button" href="chapitre-1.html">Commencer le parcours</a></p>
      </div>
      <div class="diagram" aria-label="Trajet des données dans le premier laboratoire">
        <p><strong>Un aller-retour en trois étapes</strong></p>
        <div><span>01 · Saisie</span><span>« 5 »</span></div>
        <div><span>02 · Python</span><span>5 × 5</span></div>
        <div><span>03 · Affichage</span><span>25.0</span></div>
      </div>
    </section>
    <section id="chapitres" aria-labelledby="titre-chapitres">
      <h2 id="titre-chapitres">Les chapitres de la formation</h2>
      <div class="search"><label for="recherche">Rechercher parmi les chapitres</label>
        <input id="recherche" type="search" aria-controls="liste-chapitres"><span id="resultats" role="status"></span>
      </div>
      <div id="liste-chapitres" class="grid">{cartes}</div>
      <div class="search"><span id="progression" data-total="{len(noms)}" role="status"></span><button type="button" id="reinitialiser">Réinitialiser la progression</button></div>
    </section>""")

def chapitre(numero, corps):
    nom = noms[numero - 1]
    navigation = zip(noms[:3], fichiers[:3]) if numero <= 3 else zip(noms, fichiers)
    page(fichiers[numero - 1], nom, f"""
    <div class="lesson">
      <article>
        <p class="eyebrow">Première NSI · Chapitre {numero}</p>
        <h1>{nom}</h1>
        <p class="lead">{descriptions[numero - 1]}</p>
        {corps}
        <p><button type="button" data-chapitre="{numero}">Marquer comme terminé</button> <span id="etat" role="status"></span></p>
      </article>
      <aside class="panel" aria-labelledby="dans-le-parcours"><h2 id="dans-le-parcours">Dans le parcours</h2>
        <ul>{"".join(f'<li><a href="{f}"' + (' aria-current="page"' if i == numero else '') + f'>{n}</a></li>' for i, (n, f) in enumerate(navigation, 1))}</ul>
        <a href="lab.html#lab-{numero}">Ouvrir les instructions du laboratoire</a>
      </aside>
    </div>""")

def laboratoire(numero, module, description):
    commande = " -m " + module
    return f"""<section class="panel" id="lab-{numero}">
      <h2>{noms[numero - 1]}</h2><p>{description}</p>
      <h3>POSIX</h3>{code(".venv/bin/python" + commande)}
      <h3>Windows PowerShell</h3>{code(r".\.venv\Scripts\python.exe" + commande)}
      <p><a href="{fichiers[numero - 1]}">Revenir au chapitre {numero}</a></p>
    </section>"""

def page_lab(labs):
    page("lab.html", "Laboratoires locaux", f"""
    <p class="eyebrow">Exécution Python locale</p>
    <h1>Laboratoires</h1>
    <p class="lead">Depuis la racine du dossier extrait, lancez le module Python et ouvrez l’adresse de boucle locale affichée dans le terminal. Arrêtez chaque serveur avec <kbd>Ctrl</kbd>+<kbd>C</kbd>.</p>
    <h2>Récupérer les fichiers Python</h2>
    <p>Depuis le site en ligne, <a href="https://github.com/darksathili-jpg/microAlbert-gradio-academy/archive/refs/heads/codex/pilote-p0-p2.zip">téléchargez les sources de la formation</a>, décompressez l’archive et ouvrez un terminal dans le dossier qui contient <code>requirements.txt</code> et <code>formation/</code>.</p>
    <details id="installation"><summary>Installer Python et les dépendances</summary>
      <p>Installez Python 3.12. Exécutez les commandes de votre système dans le terminal, avec une connexion à PyPI pour cette première installation.</p>
      {code("python3.12 -m venv .venv\n.venv/bin/python -m pip install -r requirements.txt")}
      {code(r"py -3.12 -m venv .venv" + "\n" + r".\.venv\Scripts\python.exe -m pip install -r requirements.txt")}
      <p>Sous Windows, utilisez PowerShell et la commande <code>py -3.12 --version</code> pour vérifier que Python 3.12 est disponible. L’exécutable de l’environnement virtuel est appelé directement, donc son activation n’est pas nécessaire.</p>
      <p>Si Python indique <code>No module named formation</code>, revenez dans le dossier contenant <code>formation/</code> et relancez la commande <code>-m</code>. Si <code>gradio</code> manque, relancez l’installation avec le Python de <code>.venv</code>.</p>
      <p>Après installation, les laboratoires fonctionnent sans API distante. Le site explique la procédure et joue les quiz en JavaScript. Les calculs des laboratoires s’exécutent dans le processus Python.</p>
    </details>
    {labs}""")

def liste(elements, balise="ul"):
    return f"<{balise}>" + "".join(f"<li>{escape(item)}</li>" for item in elements) + f"</{balise}>"


def quiz(question, choix):
    options = "".join(
        f'<label><input type="radio" name="reponse" required data-retour="{escape(retour, quote=True)}"> {escape(libelle)}</label>'
        for libelle, retour in choix
    )
    return f"""<form class="quiz">
      <fieldset><legend>{escape(question)}</legend>{options}</fieldset>
      <p><button type="submit">Vérifier la réponse</button></p>
      <p role="status"></p>
    </form>"""


def contenu(donnees, numero):
    dossier = Path("formation") / donnees["dossier"]
    exemple = code((dossier / "app.py").read_text(encoding="utf-8"))
    logique = code((dossier / f'{donnees["logique"]}.py').read_text(encoding="utf-8"))
    corrections = code((dossier / "corrections.py").read_text(encoding="utf-8"))
    source_gradio = ["interface", "number", "radio"][numero - 1]
    return f"""
        <h2>Prérequis et objectifs</h2>
        <p>{escape(donnees["prerequis"])}</p>{liste(donnees["objectifs"])}
        <h2>Modèle mental</h2><p>{escape(donnees["mental"])}</p>
        <h2>Exemple minimal</h2><p><a class="button" href="lab.html#lab-{numero}">Lancer le laboratoire</a></p>
        {exemple}
        <details><summary>Lire le calcul et la validation</summary>{logique}</details>
        <h3>Lire le code instruction par instruction</h3>
        {liste(donnees["instructions"], "ol")}
        <h3>Ce que Gradio fait à chaque étape</h3>
        {liste(donnees["contrat"], "ol")}
        <h3>Trace des données</h3>{code(donnees["trace"])}
        <h2>Expérience guidée</h2><p>{escape(donnees["experience"])}</p>
        <details><summary>Comparer avec les observations attendues</summary><p>{escape(donnees["attendus"])}</p></details>
        <h2>Exercices autonomes</h2>
        <p>{escape(donnees["autonomie"])}</p>{liste(donnees["exercices"], "ol")}
        <p><strong>Critère de réussite.</strong> {escape(donnees["critere"])}</p>
        <h2>Scénario de débogage</h2><p>{escape(donnees["debug"])}</p>
        <details><summary>Ouvrir les corrections des exercices</summary>
          <p>{escape(donnees["justification"])}</p>{corrections}
        </details>
        <details><summary>Ouvrir la correction du débogage</summary><p>{escape(donnees["solution"])}</p></details>
        <h2>Quiz de compréhension</h2>{quiz(donnees["question"], donnees["choix"])}
        <h2>Repères et sources</h2><p>{escape(donnees["programme"])}</p>
        <ul><li><a href="https://gradio.app/docs/gradio/{source_gradio}">Documentation Gradio</a></li>
        <li><a href="https://www.education.gouv.fr/bo/19/Special1/MENE1901633A.htm">Programme de première NSI</a></li></ul>
    """


def contenu_p3(d, numero):
    presentation = "".join(f"<p>{escape(p)}</p>" for p in d["cours"])
    schema = liste(d["schema"], "ol")
    chemin = Path(f"formation/p3/c{numero:02}.py")
    version = "https://github.com/gradio-app/gradio/blob/gradio%406.32.0/gradio/"
    liens = "".join(
        f'<li><a href="{escape(chemin if chemin.startswith("https://") else version + chemin)}">{escape(titre)}</a></li>'
        for titre, chemin in d["sources"]
    )
    return f"""
        <h2>Prérequis et objectifs</h2><p>{escape(d["prerequis"])}</p>{liste(d["objectifs"])}
        <h2>Cours</h2>{presentation}
        <figure class="panel"><figcaption><strong>Schéma d’exécution</strong></figcaption>{schema}</figure>
        <h2>Laboratoire Gradio</h2><p>Ce programme s’exécute en Python. Le quiz de la page s’exécute localement dans le navigateur.</p>
        <p><a class="button" href="lab.html#lab-{numero}">Lancer le laboratoire</a></p>
        <details><summary>Lire le programme du laboratoire</summary>{code(chemin.read_text(encoding="utf-8"))}</details>
        <h2>Expérience guidée</h2><p>{escape(d["experience"])}</p>
        <details><summary>Comparer avec les observations attendues</summary><p>{escape(d["attendu"])}</p></details>
        <h2>Exercices progressifs</h2>{liste(d["exercices"], "ol")}
        <h2>Débogage</h2><p>{escape(d["debug"])}</p>
        <h2>Défi autonome</h2><p>{escape(d["defi"])}</p>
        <details><summary>Ouvrir les corrections et les critères de réussite</summary><p>{escape(d["correction"])}</p></details>
        <h2>Évaluation</h2>{quiz(d["question"], d["choix"])}
        <h2>Références</h2><p>Gradio 6.32.0. Les liens Python sont versionnés au niveau de la bibliothèque.</p><ul>{liens}</ul>
    """


if __name__ == "__main__":
    for i, donnees in enumerate(CHAPITRES, 1):
        chapitre(i, contenu(donnees, i))
    for i, donnees in enumerate(SUITE, 4):
        chapitre(i, contenu_p3(donnees, i))
    modules = [f'formation.{d["dossier"]}.app' for d in CHAPITRES]
    modules += [f"formation.p3.c{i:02}" for i in range(4, len(noms) + 1)]
    page_lab("".join(
        laboratoire(i, module, descriptions[i - 1])
        for i, module in enumerate(modules, 1)
    ))
