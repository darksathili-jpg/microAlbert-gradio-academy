"""Corrections autonomes du chapitre 1."""

import math

from .carre import carre, lire_nombre


def calculer_cube(saisie: str | None) -> str:
    """Lire le même format, puis calculer le cube.

    >>> calculer_cube("-3")
    '-27.0'
    >>> calculer_cube("2,5")
    '15.625'
    >>> calculer_cube("")
    'Saisissez un nombre.'
    """
    try:
        nombre = lire_nombre(saisie)
        resultat = carre(nombre) * nombre
        if not math.isfinite(resultat):
            raise ValueError("Le cube dépasse la capacité de calcul.")
    except ValueError as erreur:
        return str(erreur)
    return str(resultat)


def calculer_carre_formate(saisie: str | None) -> str:
    """Afficher deux décimales après le calcul.

    >>> calculer_carre_formate("2,5")
    '6.25'
    >>> calculer_carre_formate("5")
    '25.00'
    >>> calculer_carre_formate("NaN")
    'Saisissez un nombre fini.'
    """
    try:
        return f"{carre(lire_nombre(saisie)):.2f}"
    except ValueError as erreur:
        return str(erreur)
