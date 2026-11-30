import doctest
import importlib

import pytest

CALCUL_2 = importlib.import_module("formation.02_composants.calcul")
CALCUL_3 = importlib.import_module("formation.03_entrees_sorties.calcul")


@pytest.mark.parametrize(("entree", "attendu"), [
    (0, 32), (100, 212), (-40, -40), (-273.15, -459.67),
    (1000, 1832), (37.5, 99.5),
])
def test_fahrenheit(entree, attendu):
    assert CALCUL_2.fahrenheit(entree) == attendu


@pytest.mark.parametrize("entree", [None, float("nan"), float("inf"), -274, 1000.01])
def test_temperature_invalide(entree):
    valeur, message = CALCUL_2.convertir(entree)
    assert valeur is None
    assert message.startswith("Saisissez")


@pytest.mark.parametrize(("entree", "mesure", "attendu"), [
    ("2 4 9", "Moyenne", (3, 5, "Moyenne calculée.")),
    ("2 4 9", "Médiane", (3, 4, "Médiane calculée.")),
    ("1,5 2,5", "Moyenne", (2, 2, "Moyenne calculée.")),
    ("1,5 2,5", "Médiane", (2, 2, "Médiane calculée.")),
    ("2", "Médiane", (1, 2, "Médiane calculée.")),
])
def test_statistiques(entree, mesure, attendu):
    assert CALCUL_3.resumer(entree, mesure) == attendu


@pytest.mark.parametrize(("entree", "mesure", "message"), [
    ("", "Moyenne", "Saisissez au moins un nombre."),
    ("1,2,3", "Moyenne", "Séparez les nombres par des espaces."),
    ("2 inf", "Moyenne", "Utilisez des nombres finis."),
    ("1000000001", "Moyenne", "Chaque nombre doit être compris entre −1 et +1 milliard."),
    ("1 " * 101, "Moyenne", "Saisissez au plus 100 nombres."),
    ("1" * 3001, "Moyenne", "La saisie dépasse 3000 caractères."),
    ("2", "Somme", "Choisissez une mesure proposée."),
])
def test_liste_invalide(entree, mesure, message):
    assert CALCUL_3.resumer(entree, mesure) == (None, None, message)


@pytest.mark.parametrize(("dossier", "total"), [
    ("01_fondamentaux", 6), ("02_composants", 5), ("03_entrees_sorties", 6),
])
def test_corrections(dossier, total):
    module = importlib.import_module(f"formation.{dossier}.corrections")
    resultat = doctest.testmod(module, verbose=True)
    assert resultat.failed == 0
    assert resultat.attempted == total


def test_debug_fonction_appelee_trop_tot():
    exemple = importlib.import_module("formation.01_fondamentaux.app")
    with pytest.raises(TypeError, match="saisie"):
        exemple.calculer_carre()
    assert exemple.creer_interface().fn is exemple.calculer_carre


def test_debug_chaine_avec_unite():
    import gradio as gr

    with pytest.raises(TypeError):
        gr.Number(precision=2).postprocess("32.00 °F")
    assert gr.Textbox().postprocess("32.00 °F") == "32.00 °F"


def test_debug_ordre_des_sorties():
    application = importlib.import_module("formation.03_entrees_sorties.app").creer_interface()
    assert [composant.label for composant in application.output_components] == [
        "Effectif", "Valeur de la mesure", "État",
    ]
    assert application.fn("2 4 9", "Moyenne") == (3, 5, "Moyenne calculée.")
