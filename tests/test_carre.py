import importlib

import pytest

module = importlib.import_module("formation.01_fondamentaux.carre")


@pytest.mark.parametrize(("nombre", "attendu"), [(5, 25), (-3, 9), (0, 0), (2.5, 6.25)])
def test_carre(nombre, attendu):
    assert module.carre(nombre) == attendu


@pytest.mark.parametrize(
    ("saisie", "message"),
    [
        (None, "Saisissez un nombre."),
        (" ", "Saisissez un nombre."),
        ("abc", "Saisissez un nombre, par exemple 2,5."),
        ("NaN", "Saisissez un nombre fini."),
        ("inf", "Saisissez un nombre fini."),
        ("1e300", "Le carré dépasse la capacité de calcul."),
    ],
)
def test_erreur(saisie, message):
    assert module.calculer_carre(saisie) == message
