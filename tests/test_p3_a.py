import doctest

from playwright.sync_api import expect

from formation.p3 import corrections_a
from test_web import auditer_lab


def test_corrections_a():
    resultat = doctest.testmod(corrections_a)
    assert resultat.attempted == 8 and resultat.failed == 0


def test_blocks(serveur, page_lab):
    with serveur("formation.p3.c04") as url:
        page_lab.goto(url)
        champ = page_lab.get_by_label("Nombre")
        resultat = page_lab.get_by_label("Résultat")
        for valeur, bouton, attendu in [
            ("3", "Doubler", "6"), ("3", "Mettre au carré", "9"),
            ("-3", "Doubler", "-6"), ("10001", "Mettre au carré", "Saisissez un nombre fini entre −10 000 et 10 000."),
        ]:
            champ.fill(valeur)
            page_lab.get_by_role("button", name=bouton).click()
            expect(resultat).to_have_value(attendu)
        auditer_lab(page_lab, "blocks")


def test_evenements(serveur, navigateur):
    with serveur("formation.p3.c05") as url:
        page = navigateur.new_page()
        try:
            page.goto(url)
            champ = page.get_by_label("Valeur", exact=True)
            resultat = page.get_by_label("Dernier calcul réussi")
            bouton = page.get_by_role("button", name="Valider et calculer")
            champ.fill("25")
            expect(page.get_by_label("Brouillon")).to_have_value("Brouillon modifié")
            expect(resultat).to_have_value("")
            bouton.click()
            expect(resultat).to_have_value("50")
            champ.fill("101")
            bouton.click()
            expect(page.get_by_label("Validation")).to_have_value("Saisissez une valeur entre 0 et 100.")
            expect(resultat).to_have_value("50")
            champ.fill("0")
            bouton.click()
            expect(resultat).to_have_value("0")
            auditer_lab(page, "evenements")
        finally:
            page.close()


def test_layout(serveur, page_lab):
    with serveur("formation.p3.c06") as url:
        page_lab.set_viewport_size({"width": 390, "height": 844})
        page_lab.goto(url)
        page_lab.get_by_label("Minutes").fill("90")
        page_lab.get_by_role("button", name="Convertir").click()
        expect(page_lab.get_by_label("Durée en heures")).to_have_value("1.5 h")
        page_lab.get_by_role("tab", name="Méthode").click()
        expect(page_lab.get_by_text("Divisez par 60.", exact=False)).to_be_visible()
        page_lab.get_by_role("tab", name="Convertir").click()
        expect(page_lab.get_by_label("Durée en heures")).to_have_value("1.5 h")
        assert page_lab.evaluate("document.documentElement.scrollWidth <= innerWidth")
        auditer_lab(page_lab, "layout")


def test_etat(serveur, page_lab, navigateur):
    with serveur("formation.p3.c07") as url:
        deuxieme = navigateur.new_page()
        try:
            page_lab.goto(url)
            deuxieme.goto(url)
            for valeur in ("1", "2"):
                page_lab.get_by_role("button", name="Ajouter").click()
                expect(page_lab.get_by_label("Compteur")).to_have_value(valeur)
            expect(deuxieme.get_by_label("Compteur")).to_have_value("0")
            deuxieme.get_by_role("button", name="Ajouter").click()
            expect(deuxieme.get_by_label("Compteur")).to_have_value("1")
            page_lab.get_by_role("button", name="Réinitialiser").click()
            expect(page_lab.get_by_label("Compteur")).to_have_value("0")
            expect(deuxieme.get_by_label("Compteur")).to_have_value("1")
            auditer_lab(page_lab, "etat")
        finally:
            deuxieme.close()


def test_theme(serveur, page_lab):
    with serveur("formation.p3.c08") as url:
        page_lab.goto(url)
        panneau = page_lab.locator("#panneau-microalbert:visible")
        expect(panneau).to_have_css("border-top-width", "2px")
        bouton = page_lab.get_by_role("button", name="Vérifier le panneau")
        bouton.focus()
        page_lab.keyboard.press("Enter")
        expect(page_lab.get_by_label("État du panneau")).to_have_value("Panneau accessible au clavier.")
        auditer_lab(page_lab, "theme")
