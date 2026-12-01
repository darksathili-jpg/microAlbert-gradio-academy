import doctest
import json

import httpx
import pytest
from playwright.sync_api import expect

from formation.p3 import c12, c13, c14, c15, c16, corrections_c
from test_web import auditer_lab


@pytest.mark.parametrize(("statut", "message"), [
    (401, "Authentification refusée."), (403, "Accès au modèle refusé."),
    (429, "Quota ou débit dépassé."), (503, "Le service a répondu HTTP 503."),
])
def test_albert_refus(statut, message):
    transport = httpx.MockTransport(lambda r: httpx.Response(statut))
    with httpx.Client(base_url=c12.ORIGINE, transport=transport) as client:
        assert c12.envoyer(client, "fictif", "question") == (message, "Modèle renvoyé indisponible")


def test_albert_modele_et_delai():
    def service(requete):
        if requete.url.path == "/v1/models":
            return c12.transport_fictif(requete)
        charge = json.loads(requete.content)
        assert charge["model"] == c12.MODELE_FICTIF and charge["max_tokens"] == 128
        assert charge["messages"] == [{"role": "user", "content": "question fictive"}]
        assert "Authorization" not in requete.headers
        raise httpx.ReadTimeout("Délai", request=requete)
    with httpx.Client(base_url=c12.ORIGINE, transport=httpx.MockTransport(service)) as client:
        assert c12.modele_disponible(client, c12.MODELE_FICTIF) == c12.MODELE_FICTIF
        with pytest.raises(ValueError):
            c12.modele_disponible(client, "inconnu")
        assert c12.envoyer(client, c12.MODELE_FICTIF, "question fictive")[0] == "Délai dépassé."
        assert c12.envoyer(client, c12.MODELE_FICTIF, "x" * 501)[1] == "Aucun appel"
        assert c12.envoyer(client, c12.MODELE_FICTIF, None)[1] == "Aucun appel"


def test_conversation_bornee():
    historique = []
    for _ in range(8):
        suivant, _ = c13.repondre("Café", historique)
        assert suivant is not historique
        historique = suivant
    assert len(historique) == 12
    assert [m["role"] for m in historique] == ["user", "assistant"] * 6
    assert historique[-1]["content"].endswith("4")
    assert c13.repondre("", historique)[0] is historique
    assert c13.repondre(None, None)[0] == []


def test_flux_et_adaptateur():
    assert list(c14.produire("a b c", 0)) == ["a", "a b", "a b c"]
    assert list(c14.produire(None, 0))[0].startswith("Saisissez")
    assert c15.produire(lambda s: pytest.fail(s), None).startswith("Saisissez")
    def ollama(requete):
        charge = json.loads(requete.content)
        assert charge["options"] == {"num_ctx": 1024, "num_predict": 128}
        assert charge["stream"] is False
        return httpx.Response(200, json={"message": {"content": "Fictif"}})
    with httpx.Client(base_url="http://127.0.0.1:11434", transport=httpx.MockTransport(ollama)) as client:
        assert c15.appeler_ollama(client, "petit-fictif", "bonjour") == "Fictif"


def test_tuteur_regles():
    assert c16.etape(None, 0, False)[:2] == (0, False)
    assert c16.etape("2", 0, False)[:2] == (0, True)
    assert c16.etape("3", 2, False)[:2] == (3, True)
    assert c16.etape("3", 3, True)[2].startswith("Activité terminée")


def test_corrections_c():
    resultat = doctest.testmod(corrections_c)
    assert resultat.attempted == 5 and not resultat.failed


def test_albert_lab(serveur, page_lab, monkeypatch):
    monkeypatch.delenv("ACADEMY_ALBERT_REAL", raising=False)
    with serveur("formation.p3.c12") as url:
        page_lab.goto(url)
        expect(page_lab.get_by_label("Modèle sélectionné")).to_have_value(c12.MODELE_FICTIF)
        page_lab.get_by_label("Question fictive").fill("Quel est le rôle de Blocks ?")
        page_lab.get_by_role("button", name="Envoyer").click()
        expect(page_lab.get_by_label("Réponse", exact=True)).to_have_value("Réponse déterministe. Aucun modèle distant appelé.")
        expect(page_lab.get_by_label("Modèle renvoyé par l’API")).to_have_value(c12.MODELE_FICTIF)
        auditer_lab(page_lab, "albert")


def test_conversation_lab(serveur, page_lab, navigateur):
    with serveur("formation.p3.c13") as url:
        autre = navigateur.new_page()
        try:
            page_lab.goto(url)
            autre.goto(url)
            champ = page_lab.get_by_label("Message", exact=True)
            for valeur in ("Bonjour", "Café"):
                champ.fill(valeur)
                page_lab.get_by_role("button", name="Ajouter le message").click()
                expect(page_lab.get_by_text(valeur, exact=True)).to_be_visible()
            autre.get_by_label("Message", exact=True).fill("Autre session")
            autre.get_by_role("button", name="Ajouter le message").click()
            expect(autre.get_by_text("Autre session", exact=True)).to_be_visible()
            expect(autre.get_by_text("Café", exact=True)).to_have_count(0)
            auditer_lab(page_lab, "conversation")
            page_lab.get_by_role("button", name="Effacer la conversation").click()
            expect(page_lab.get_by_label("État")).to_have_value("Historique effacé.")
            expect(page_lab.get_by_text("Café", exact=True)).to_have_count(0)
            expect(autre.get_by_text("Autre session", exact=True)).to_be_visible()
        finally:
            autre.close()


def test_stream_lab(serveur, page_lab):
    with serveur("formation.p3.c14") as url:
        page_lab.goto(url)
        champ = page_lab.get_by_label("Suite de mots")
        champ.fill("un deux trois")
        page_lab.get_by_role("button", name="Démarrer le flux").click()
        resultat = page_lab.get_by_label("Texte reçu")
        expect(resultat).to_have_value("un deux trois")
        longue = "début " + "milieu " * 18 + "fin"
        champ.fill(longue)
        page_lab.get_by_role("button", name="Démarrer le flux").click()
        expect(resultat).to_have_value("début")
        with page_lab.expect_response(lambda r: r.url.endswith("/cancel") and r.request.method == "POST") as annulation:
            page_lab.get_by_role("button", name="Interrompre").click()
        assert annulation.value.ok
        assert resultat.input_value() != longue
        champ.fill("reprise")
        page_lab.get_by_role("button", name="Démarrer le flux").click()
        expect(resultat).to_have_value("reprise")
        auditer_lab(page_lab, "stream")


def test_modele_local_lab(serveur, page_lab, monkeypatch):
    monkeypatch.delenv("ACADEMY_OLLAMA_MODEL", raising=False)
    with serveur("formation.p3.c15") as url:
        page_lab.goto(url)
        expect(page_lab.get_by_label("Adaptateur sélectionné")).to_have_value("Simulation Python, sans modèle neuronal")
        page_lab.get_by_label("Instruction locale").fill("Expliquez State")
        page_lab.get_by_role("button", name="Exécuter").click()
        expect(page_lab.get_by_label("Résultat")).to_have_value(c15.FICHES["state"])
        auditer_lab(page_lab, "modele-local")


def test_tuteur_lab(serveur, page_lab):
    with serveur("formation.p3.c16") as url:
        page_lab.goto(url)
        reponse = page_lab.get_by_label("Votre réponse")
        retour = page_lab.get_by_label("Retour pédagogique")
        for valeur, attendu in [("3", c16.INDICES[0]), ("2", "Exact. Il y a quatre intervalles et chacun mesure 2."),
                                ("3", "Activité terminée. Recommencez pour un nouvel essai.")]:
            reponse.fill(valeur)
            page_lab.get_by_role("button", name="Proposer").click()
            expect(retour).to_have_value(attendu)
        page_lab.get_by_role("button", name="Recommencer").click()
        expect(retour).to_have_value("")
        auditer_lab(page_lab, "tuteur")
