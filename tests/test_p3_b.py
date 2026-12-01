import doctest

import httpx
import pytest
from playwright.sync_api import expect

from formation.p3 import c09, c10, c11, corrections_b
from test_web import auditer_lab


def test_echantillonnage():
    donnees = c09.echantillonner(2, 5)
    assert list(donnees.columns) == ["x", "y"]
    assert donnees["y"].tolist() == pytest.approx([0, -2, 0, 2, 0])
    with pytest.raises(ValueError):
        c09.echantillonner(1, 1)


@pytest.mark.parametrize(("seuil", "total"), [(0, 16384), (128, 8192), (255, 64)])
def test_masque(seuil, total):
    image, masque, message = c10.segmenter(seuil)
    assert image.mode == "RGB" and image.size == (256, 64)
    assert masque.mode == "L"
    assert masque.histogram()[255] == total
    assert message == f"{total} pixels retenus."


def test_rest_erreurs_transport():
    def en_retard(requete):
        raise httpx.ReadTimeout("Délai", request=requete)
    with httpx.Client(base_url="http://127.0.0.1", transport=httpx.MockTransport(en_retard)) as client:
        assert c11.lire_temperature(client, "Brest", "Normal") == "Délai dépassé."
        assert c11.lire_temperature(client, "Paris", "Normal") == "Choix inconnu."
    mock = httpx.MockTransport(lambda r: httpx.Response(200, json={"temp": 12}))
    with httpx.Client(base_url="http://127.0.0.1", transport=mock) as client:
        assert c11.lire_temperature(client, "Brest", "Normal") == "Structure JSON invalide."


def test_corrections_b():
    resultat = doctest.testmod(corrections_b)
    assert resultat.attempted == 3 and not resultat.failed


def test_graphique(serveur, page_lab):
    with serveur("formation.p3.c09") as url:
        page_lab.goto(url)
        page_lab.get_by_role("button", name="Tracer").click()
        expect(page_lab.get_by_label("Bilan numérique")).to_have_value("21 points, maximum absolu observé : 1.000.")
        auditer_lab(page_lab, "graphique")


def test_image(serveur, page_lab):
    with serveur("formation.p3.c10") as url:
        page_lab.goto(url)
        page_lab.get_by_role("button", name="Segmenter").click()
        expect(page_lab.get_by_label("Nombre de pixels retenus")).to_have_value("8192 pixels retenus.")
        assert page_lab.locator("img").count() >= 2
        auditer_lab(page_lab, "image")


def test_rest(serveur, page_lab):
    with serveur("formation.p3.c11") as url:
        page_lab.goto(url)
        bouton = page_lab.get_by_role("button", name="Interroger le service")
        bouton.click()
        expect(page_lab.get_by_label("Réponse")).to_have_value("Brest : 14 °C (donnée fictive).")
        for choix, attendu in [
            ("Indisponible", "Service indisponible (HTTP 503)."),
            ("Contenu invalide", "Réponse JSON invalide."),
        ]:
            page_lab.get_by_label("Scénario").click()
            page_lab.get_by_role("option", name=choix, exact=True).click()
            bouton.click()
            expect(page_lab.get_by_label("Réponse")).to_have_value(attendu)
        auditer_lab(page_lab, "rest")
