"""Corrections autonomes du chapitre 2."""
from .calcul import fahrenheit, valider_celsius


def kelvin(celsius: float | None) -> float:
    """Convertir en kelvins en conservant la validation du laboratoire.

    >>> kelvin(-273.15)
    0.0
    >>> kelvin(0)
    273.15
    >>> kelvin(None)
    Traceback (most recent call last):
    ...
    ValueError: Saisissez une température finie.
    """
    return round(valider_celsius(celsius) + 273.15, 2)


def convertir_avec_unite(celsius: float | None) -> str:
    """Produire une chaîne pour un composant Textbox.

    >>> convertir_avec_unite(0)
    '32.00 °F'
    >>> convertir_avec_unite(None)
    'Saisissez une température finie.'
    """
    try:
        return f"{fahrenheit(celsius):.2f} °F"
    except ValueError as erreur:
        return str(erreur)
