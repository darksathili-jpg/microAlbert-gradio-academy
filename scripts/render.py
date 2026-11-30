from pathlib import Path
from html import escape

docs = Path("docs")

def page(fichier, titre, contenu):
    texte = f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titre} · MicroAlbert Gradio Academy</title>
  <link rel="stylesheet" href="assets/style.css">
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
    (docs / fichier).write_text(texte, encoding="utf-8")

def code(texte):
    return '<pre tabindex="0" aria-label="Extrait de code"><code>' + escape(texte.strip()) + '</code></pre>'

noms = ["Le carré d’un nombre", "Composants et types", "Statistiques d’une liste"]
descriptions = [
    "Suivez une saisie du navigateur jusqu’au calcul Python, puis observez la réponse.",
    "Convertissez des Celsius en Fahrenheit et validez la valeur reçue.",
    "Distribuez un résultat Python entre plusieurs composants Gradio.",
]
fichiers = [f"chapitre-{i}.html" for i in range(1, 4)]
cartes = "".join(
    f'<article class="card"><h3>{nom}</h3><p>{description}</p><a href="{fichier}">Lire le chapitre {i}</a></article>'
    for i, (nom, description, fichier) in enumerate(zip(noms, descriptions, fichiers), 1)
)

page("index.html", "Accueil", f"""
    <section class="hero">
      <div>
        <p class="eyebrow">Parcours enseignant · Première NSI</p>
        <h1>De Python<br>à Gradio<span aria-hidden="true">.</span></h1>
        <p class="lead">Construisez trois interfaces locales et suivez le trajet des données, du formulaire à la fonction Python.</p>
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
      <h2 id="titre-chapitres">Les trois chapitres du pilote</h2>
      <div class="search"><label for="recherche">Rechercher parmi les chapitres</label>
        <input id="recherche" type="search" aria-controls="liste-chapitres"><span id="resultats" role="status"></span>
      </div>
      <div id="liste-chapitres" class="grid">{cartes}</div>
      <div class="search"><span id="progression" role="status"></span><button type="button" id="reinitialiser">Réinitialiser la progression</button></div>
    </section>""")

def chapitre(numero, corps):
    nom = noms[numero - 1]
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
        <ul>{"".join(f'<li><a href="{f}"' + (' aria-current="page"' if i == numero else '') + f'>{n}</a></li>' for i, (n, f) in enumerate(zip(noms, fichiers), 1))}</ul>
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
    <details><summary>Installer Python et les dépendances</summary>
      <p>Installez Python 3.12. Exécutez les commandes de votre système dans le terminal, avec une connexion à PyPI pour cette première installation.</p>
      {code("python3.12 -m venv .venv\n.venv/bin/python -m pip install -r requirements.txt")}
      {code(r"py -3.12 -m venv .venv" + "\n" + r".\.venv\Scripts\python.exe -m pip install -r requirements.txt")}
      <p>Après installation, les laboratoires fonctionnent sans API distante. Le site explique la procédure et joue les quiz en JavaScript. Les calculs des laboratoires s’exécutent dans le processus Python.</p>
    </details>
    {labs}""")

if __name__ == "__main__":
    for i in range(1, 4):
        chapitre(i, '<h2>Expérience guidée</h2><p>Prédisez le résultat, puis ouvrez le laboratoire pour le vérifier.</p>')
    page_lab(laboratoire(1, "formation.01_fondamentaux.app", "Essayez 5, puis -3. Observez le résultat affiché."))
