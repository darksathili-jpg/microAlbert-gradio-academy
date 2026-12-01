import subprocess
from pathlib import Path

import pytest

REFERENCE = "837601bade11efc176ac83264e882839debce030"
RACINE = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def fichiers_pilote():
    chemins = [f"chapitre-{n}.html" for n in range(1, 4)]
    chemins += ["assets/style.css", "assets/site.js", "assets/favicon.png"]
    return {
        chemin: subprocess.check_output(
            ["git", "show", f"{REFERENCE}:docs/{chemin}"], cwd=RACINE
        )
        for chemin in chemins
    }


@pytest.mark.parametrize(("largeur", "hauteur", "theme"), [
    (1440, 900, "clair"), (1024, 768, "sombre"), (390, 844, "projection"),
])
def test_visuel_pilote(navigateur, site_local, fichiers_pilote, largeur, hauteur, theme):
    page = navigateur.new_page(viewport={"width": largeur, "height": hauteur})
    alias = site_local + "archive-p2/"
    types = {".html": "text/html; charset=utf-8", ".css": "text/css",
             ".js": "application/javascript", ".png": "image/png"}

    def reference(route):
        nom = route.request.url.removeprefix(alias)
        route.fulfill(body=fichiers_pilote[nom], content_type=types[Path(nom).suffix])

    page.route(alias + "**", reference)
    try:
        for numero in range(1, 4):
            captures = []
            for racine in (alias, site_local):
                page.goto(f"{racine}chapitre-{numero}.html")
                page.get_by_role("combobox", name="Affichage").select_option(theme)
                captures.append(page.screenshot(animations="disabled"))
            assert captures[0] == captures[1], (numero, theme, largeur)
    finally:
        page.close()
