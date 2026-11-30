from playwright.sync_api import expect

from test_web import auditer_lab


def test_lab_conversion(serveur, page_lab):
    with serveur("formation.02_composants.app") as url:
        page_lab.goto(url)
        champ = page_lab.get_by_label("Température (°C)")
        resultat = page_lab.get_by_label("Température (°F)")
        etat = page_lab.get_by_label("État")
        for saisie, valeur, message in [
            ("0", "32", "Conversion effectuée."),
            ("-40", "-40", "Conversion effectuée."),
            ("-274", "", "Saisissez une température entre −273,15 et 1000 °C."),
            ("", "", "Saisissez une température finie."),
            ("100", "212", "Conversion effectuée."),
        ]:
            champ.fill(saisie)
            page_lab.get_by_role("button", name="Convertir").click()
            expect(etat).to_have_value(message)
            expect(resultat).to_have_value(valeur)
        auditer_lab(page_lab, "conversion")


def test_lab_statistiques(serveur, page_lab):
    with serveur("formation.03_entrees_sorties.app") as url:
        page_lab.goto(url)
        nombres = page_lab.get_by_label("Nombres séparés par des espaces")
        bouton = page_lab.get_by_role("button", name="Calculer")
        effectif = page_lab.get_by_label("Effectif")
        resultat = page_lab.get_by_label("Valeur de la mesure")
        etat = page_lab.get_by_label("État")
        for saisie, mesure, compte, valeur, message in [
            ("2 4 9", "Moyenne", "3", "5", "Moyenne calculée."),
            ("1,5 2,5", "Médiane", "2", "2", "Médiane calculée."),
            ("1,2,3", "Médiane", "", "", "Séparez les nombres par des espaces."),
            ("2 4 9", "Médiane", "3", "4", "Médiane calculée."),
        ]:
            nombres.fill(saisie)
            page_lab.get_by_role("radio", name=mesure).check()
            bouton.click()
            expect(etat).to_have_value(message)
            expect(effectif).to_have_value(compte)
            expect(resultat).to_have_value(valeur)
        auditer_lab(page_lab, "statistiques")
