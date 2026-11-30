"""Corrections autonomes du chapitre 3."""

from .calcul import lire_liste


def calculer_etendue(saisie: str | None) -> tuple[float | None, str]:
    """Renvoyer le maximum moins le minimum.

    >>> calculer_etendue("2 4 9")
    (7.0, 'Étendue calculée.')
    >>> calculer_etendue("2")
    (0.0, 'Étendue calculée.')
    >>> calculer_etendue("")
    (None, 'Saisissez au moins un nombre.')
    """
    try:
        valeurs = lire_liste(saisie)
    except ValueError as erreur:
        return None, str(erreur)
    return max(valeurs) - min(valeurs), "Étendue calculée."


def resumer_extremes(saisie: str | None) -> tuple[int | None, float | None, float | None]:
    """Renvoyer effectif, minimum, maximum dans cet ordre.

    >>> resumer_extremes("9 2 4")
    (3, 2.0, 9.0)
    >>> resumer_extremes("-2")
    (1, -2.0, -2.0)
    >>> resumer_extremes("nan")
    (None, None, None)
    """
    try:
        valeurs = lire_liste(saisie)
    except ValueError:
        return None, None, None
    return len(valeurs), min(valeurs), max(valeurs)
