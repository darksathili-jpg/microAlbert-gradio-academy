import json
import os
from pathlib import Path

import pytest
from playwright.sync_api import expect

RACINE = Path(__file__).resolve().parents[1]
AXE = RACINE / "node_modules/axe-core/axe.min.js"
THEMES = ["clair", "sombre", "projection"]
TAILLES = [(1440, 900), (1024, 768), (390, 844)]


@pytest.mark.parametrize("ecran", ["index", "chapitre-1", "chapitre-2", "chapitre-3", "lab"])
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize(("largeur", "hauteur"), TAILLES)
def test_rendu(ecran, theme, largeur, hauteur, navigateur, site_local):
    page = navigateur.new_page(viewport={"width": largeur, "height": hauteur})
    erreurs = []
    externes = []
    page.on("pageerror", lambda erreur: erreurs.append(str(erreur)))
    page.on("console", lambda ligne: erreurs.append(ligne.text) if ligne.type == "error" else None)
    try:
        def autoriser_local(route):
            if route.request.url.startswith(site_local):
                route.continue_()
            else:
                externes.append(route.request.url)
                route.abort()

        page.route("**/*", autoriser_local)
        page.goto(site_local + f"{ecran}.html")
        page.keyboard.press("Tab")
        expect(page.get_by_role("link", name="Aller au contenu")).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.locator("main")).to_be_focused()
        page.locator("main").evaluate("(element) => element.blur()")
        page.evaluate("scrollTo(0, 0)")
        page.get_by_label("Affichage").select_option(theme)
        expect(page.locator("html")).to_have_attribute("data-theme", theme)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.add_script_tag(path=AXE)
        audit = page.evaluate("async () => await axe.run({runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']})")
        dossier = os.environ.get("CAPTURES_WEB")
        if dossier:
            base = Path(dossier) / f"{ecran}-{theme}-{largeur}x{hauteur}"
            page.screenshot(path=base.with_suffix(".png"))
            base.with_suffix(".json").write_text(json.dumps(
                {cle: audit[cle] for cle in ["violations", "incomplete"]},
                ensure_ascii=False, indent=2), encoding="utf-8")
        assert not audit["violations"], [(v["id"], v["impact"]) for v in audit["violations"]]
        assert not erreurs, erreurs
        assert not externes, externes
    finally:
        page.close()


def auditer_lab(page, nom):
    page.add_script_tag(path=AXE)
    audit = page.evaluate("async () => await axe.run({runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']})")
    dossier = os.environ.get("CAPTURES_WEB")
    if dossier:
        base = Path(dossier) / f"gradio-{nom}"
        page.screenshot(path=base.with_suffix(".png"))
        base.with_suffix(".json").write_text(json.dumps(
            {cle: audit[cle] for cle in ["violations", "incomplete"]},
            ensure_ascii=False, indent=2), encoding="utf-8")
    graves = [v for v in audit["violations"] if v["impact"] in {"serious", "critical"}]
    assert not graves, [(v["id"], v["impact"], [n["target"] for n in v["nodes"]]) for v in graves]
