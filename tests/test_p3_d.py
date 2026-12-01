import doctest

from playwright.sync_api import expect

from formation.p3 import bilan, c17, c19, corrections_d
from test_web import auditer_lab


def test_fichiers_limites():
    texte, image, son = c17.exemple()
    assert c17.examiner(texte, image, son) == "7 caractères | 16 × 8 px | 0.100 s"
    assert c17.examiner(b"x" * 100001, image, son).startswith("Fournissez")
    assert c17.examiner(texte, b"faux PNG", son).startswith("Contenu invalide.")
    assert c17.examiner(texte, image, son[:-4]) == "Durée WAV hors limites ou données tronquées."


def test_limites_conversion_et_bilan():
    assert c19.convertir(0, "cm") == "0 m"
    assert c19.convertir(100000, "m") == "100000 m"
    assert c19.convertir(100001, "m") == "Longueur hors limites."
    assert c19.convertir(float("nan"), "m") == "Longueur hors limites."
    assert c19.convertir("2", "cm") == "Longueur hors limites."
    assert c19.convertir(2, []) == "Unité hors catalogue."
    assert c19.convertir(2, "inconnue") == "Unité hors catalogue."
    assert bilan.resumer("2 4 9", "Médiane") == (4, "Médiane de 3 valeurs fictives.")
    assert bilan.resumer("2 4 9", "Étendue") == (7, "Étendue de 3 valeurs fictives.")
    assert bilan.resumer(None, "Médiane") == (None, "Entrez entre 1 et 30 valeurs.")
    assert bilan.resumer("1 inf", "Médiane") == (None, "Valeur hors limites.")
    assert bilan.resumer("1 " * 31, "Médiane") == (None, "Entrez entre 1 et 30 valeurs.")


def test_corrections_d():
    resultat = doctest.testmod(corrections_d)
    assert resultat.attempted == 2 and not resultat.failed


def test_multimodal(serveur, page_lab):
    with serveur("formation.p3.c17") as url:
        page_lab.goto(url)
        resultat = page_lab.get_by_label("Bilan")
        page_lab.get_by_role("button", name="Analyser les exemples synthétiques").click()
        expect(resultat).to_have_value("7 caractères | 16 × 8 px | 0.100 s")
        page_lab.get_by_role("button", name="Analyser les fichiers", exact=True).click()
        expect(resultat).to_have_value("Fournissez trois fichiers entre 1 et 100 000 octets.")
        fichiers = [
            {"name": "texte.txt", "mimeType": "text/plain", "buffer": c17.exemple()[0]},
            {"name": "image.png", "mimeType": "image/png", "buffer": c17.exemple()[1]},
            {"name": "audio.wav", "mimeType": "audio/wav", "buffer": c17.exemple()[2]},
        ]
        for nom, fichier in zip(("texte", "image", "audio"), fichiers):
            page_lab.locator(f"#fichier-{nom} input[type=file]").set_input_files(fichier)
        for fichier in fichiers:
            expect(page_lab.get_by_role("cell", name=fichier["name"], exact=True)).to_be_visible()
        page_lab.get_by_role("button", name="Analyser les fichiers", exact=True).click()
        expect(resultat).to_have_value("7 caractères | 16 × 8 px | 0.100 s")
        auditer_lab(page_lab, "multimodal")


def test_file_concurrente(serveur, page_lab, navigateur):
    with serveur("formation.p3.c18") as url:
        deuxieme = navigateur.new_page()
        try:
            page_lab.goto(url)
            deuxieme.goto(url)
            page_lab.get_by_label("Valeur").fill("3")
            deuxieme.get_by_label("Valeur").fill("4")
            page_lab.get_by_role("button", name="Double").click()
            deuxieme.get_by_role("button", name="Carré").click()
            expect(page_lab.get_by_label("Résultat et concurrence")).to_have_value("6 | tâches actives à l’entrée : 1")
            expect(deuxieme.get_by_label("Résultat et concurrence")).to_have_value("16 | tâches actives à l’entrée : 1")
            auditer_lab(page_lab, "file-concurrente")
        finally:
            deuxieme.close()


def test_validation_lab(serveur, page_lab):
    with serveur("formation.p3.c19") as url:
        page_lab.goto(url)
        champ = page_lab.get_by_label("Longueur", exact=True)
        for valeur, attendu in [("250", "2.5 m"), ("-1", "Longueur hors limites.")]:
            champ.fill(valeur)
            page_lab.get_by_role("button", name="Convertir").click()
            expect(page_lab.get_by_label("Longueur en mètres")).to_have_value(attendu)
        auditer_lab(page_lab, "validation")


def test_architecture_lab(serveur, page_lab):
    with serveur("formation.p3.c20") as url:
        page_lab.goto(url)
        champ = page_lab.get_by_label("Valeurs séparées par des espaces")
        champ.fill("2 4 9")
        bouton = page_lab.get_by_role("button", name="Analyser")
        bouton.click()
        expect(page_lab.get_by_label("Mesure calculée")).to_have_value("4")
        page_lab.get_by_role("radio", name="Étendue").check()
        bouton.click()
        expect(page_lab.get_by_label("Mesure calculée")).to_have_value("7")
        champ.fill("2 rien")
        bouton.click()
        expect(page_lab.get_by_label("Bilan")).to_have_value("Chaque valeur doit être un nombre.")
        expect(page_lab.get_by_label("Mesure calculée")).to_have_value("")
        auditer_lab(page_lab, "architecture")


def test_impression_dernier_chapitre(navigateur, site_local):
    page = navigateur.new_page()
    try:
        assert page.goto(site_local + "chapitre-20.html").ok
        page.get_by_role("combobox", name="Affichage").select_option("sombre")
        page.emulate_media(media="print")
        expect(page.locator("header")).to_be_hidden()
        expect(page.get_by_role("heading", name="Assembler et livrer une application")).to_be_visible()
        assert page.locator("body").evaluate("(e) => getComputedStyle(e).backgroundColor") == "rgb(255, 255, 255)"
        assert page.pdf().startswith(b"%PDF-")
    finally:
        page.close()
