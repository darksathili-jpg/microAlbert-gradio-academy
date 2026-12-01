from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import expect

RACINE = Path(__file__).resolve().parents[1]
PAGES = ["index", "chapitre-1", "chapitre-2", "chapitre-3", "lab"]


def test_liens_et_ressources(navigateur, site_local):
    page = navigateur.new_page()
    documents = {}
    liens = []
    try:
        for fichier in PAGES:
            url = site_local + fichier + ".html"
            assert page.goto(url).ok
            documents[url] = set(page.locator("[id]").evaluate_all("(elements) => elements.map((e) => e.id)"))
            liens.extend(page.locator("a[href], link[href], script[src]").evaluate_all(
                "(elements) => elements.map((e) => e.href || e.src)"
            ))
        internes = {url for url in liens if url.startswith(site_local)}
        assert len(internes) == 17, sorted(internes)
        for url in internes:
            cible, _, fragment = url.partition("#")
            assert Path(RACINE / "docs" / unquote(urlsplit(cible).path.removeprefix("/docs/"))).is_file()
            if fragment:
                assert unquote(fragment) in documents[cible], url
            assert page.request.get(cible).ok, url
    finally:
        page.close()


def test_recherche_progression_quiz(navigateur, site_local):
    page = navigateur.new_page()
    try:
        page.goto(site_local)
        recherche = page.get_by_role("searchbox")
        recherche.fill("carre")
        expect(page.get_by_role("link", name="Lire le chapitre 1")).to_be_visible()
        expect(page.get_by_role("link", name="Lire le chapitre 2")).to_be_hidden()
        recherche.fill("introuvable")
        expect(page.get_by_text("Aucun chapitre.")).to_be_visible()
        recherche.fill("")
        page.get_by_label("Affichage").select_option("sombre")
        for numero, bonne_reponse in enumerate([1, 2, 0], 1):
            page.get_by_role("link", name=f"Lire le chapitre {numero}").click()
            expect(page.locator("html")).to_have_attribute("data-theme", "sombre")
            quiz = page.locator(".quiz")
            for position in range(3):
                quiz.get_by_role("radio").nth(position).check()
                quiz.get_by_role("button").click()
                texte = quiz.get_by_role("status").inner_text()
                assert texte
                assert texte.startswith("Exact.") == (position == bonne_reponse)
            correction = page.get_by_text("Ouvrir les corrections des exercices", exact=True)
            expect(page.locator("details").filter(has=correction)).not_to_have_attribute("open", "")
            correction.click()
            expect(page.locator("details").filter(has=correction)).to_have_attribute("open", "")
            page.get_by_role("button", name="Marquer comme terminé").click()
            expect(page.get_by_text("Chapitre terminé", exact=True)).to_be_visible()
            page.get_by_role("link", name="Chapitres", exact=True).click()
            expect(page.get_by_text(f"{numero} / 3 chapitres terminés")).to_be_visible()
        page.get_by_role("button", name="Réinitialiser la progression").click()
        expect(page.get_by_text("0 / 3 chapitres terminés")).to_be_visible()
        page.reload()
        expect(page.get_by_text("0 / 3 chapitres terminés")).to_be_visible()
    finally:
        page.close()


def test_impression(navigateur, site_local):
    page = navigateur.new_page()
    try:
        page.goto(site_local + "chapitre-1.html")
        page.get_by_label("Affichage").select_option("sombre")
        page.emulate_media(media="print")
        expect(page.locator("header")).to_be_hidden()
        expect(page.get_by_role("heading", name="Le carré d’un nombre")).to_be_visible()
        assert page.locator("body").evaluate("(e) => getComputedStyle(e).backgroundColor") == "rgb(255, 255, 255)"
    finally:
        page.close()


def test_progression_stockage_indisponible(navigateur, site_local):
    page = navigateur.new_page()
    page.add_init_script(
        "Storage.prototype.setItem = () => { throw new DOMException('Quota', 'QuotaExceededError'); };"
    )
    try:
        page.goto(site_local + "chapitre-1.html")
        bouton = page.get_by_role("button", name="Marquer comme terminé")
        bouton.click()
        expect(page.get_by_text("Le navigateur ne permet pas d’enregistrer la progression.")).to_be_visible()
        expect(bouton).to_be_enabled()
        page.get_by_role("link", name="Chapitres", exact=True).click()
        page.get_by_role("button", name="Réinitialiser la progression").click()
        expect(page.get_by_text("La progression n’a pas pu être réinitialisée.")).to_be_visible()
    finally:
        page.close()
