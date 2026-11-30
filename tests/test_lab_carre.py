import os
from pathlib import Path

from playwright.sync_api import expect


def test_lab_carre(serveur, navigateur):
    with serveur("formation.01_fondamentaux.app") as url:
        page = navigateur.new_page(viewport={"width": 1440, "height": 900})
        try:
            page.goto(url)
            for entree, sortie in [
                ("5", "25.0"), ("-3", "9.0"), ("0", "0.0"), ("2,5", "6.25"),
                ("", "Saisissez un nombre."),
                ("NaN", "Saisissez un nombre fini."),
                ("xyz", "Saisissez un nombre, par exemple 2,5."),
            ]:
                page.get_by_role("textbox", name="Nombre").fill(entree)
                page.get_by_role("button", name="Calculer").click()
                expect(page.get_by_role("textbox", name="Résultat")).to_have_value(sortie)
                dossier = os.environ.get("CAPTURES_P0")
                if dossier and entree == "5":
                    page.screenshot(path=Path(dossier) / "carre-5.png")
        finally:
            page.close()
