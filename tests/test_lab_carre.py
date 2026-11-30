import os
from pathlib import Path

from playwright.sync_api import expect

from test_web import auditer_lab


def test_lab_carre(serveur, page_lab):
    with serveur("formation.01_fondamentaux.app") as url:
        page_lab.goto(url)
        for entree, sortie in [
            ("-3", "9.0"), ("0", "0.0"), ("2,5", "6.25"),
            ("", "Saisissez un nombre."),
            ("NaN", "Saisissez un nombre fini."),
            ("xyz", "Saisissez un nombre, par exemple 2,5."),
            ("5", "25.0"),
        ]:
            page_lab.get_by_role("textbox", name="Nombre").fill(entree)
            page_lab.get_by_role("button", name="Calculer").click()
            expect(page_lab.get_by_role("textbox", name="Résultat")).to_have_value(sortie)
            dossier = os.environ.get("CAPTURES_P0")
            if dossier and entree == "5":
                page_lab.screenshot(path=Path(dossier) / "carre-5.png")
        auditer_lab(page_lab, "carre")
