"""Corrections exécutables des exercices de logique du lot A."""


def double_annonce(nombre):
    """
    >>> double_annonce(3)
    'Double : 6'
    >>> double_annonce(None)
    'Nombre requis.'
    """
    return "Nombre requis." if nombre is None else f"Double : {2 * nombre:g}"


def calcul_triple(nombre):
    """
    >>> calcul_triple(25)
    '75'
    >>> calcul_triple(0)
    '0'
    """
    return f"{3 * nombre:g}"


def minutes_secondes(duree):
    """
    >>> minutes_secondes(90)
    '1 min 30 s'
    """
    minutes, secondes = divmod(duree, 60)
    return f"{minutes} min {secondes} s"


def retirer(compteur):
    """
    >>> retirer(2)
    (1, '1')
    >>> retirer(0)
    (0, '0')
    """
    suivant = max(0, compteur - 1)
    return suivant, str(suivant)


def historique_court(historique, valeur):
    """
    >>> historique_court([1, 2, 3], 4)
    [2, 3, 4]
    """
    return (historique + [valeur])[-3:]


STYLE_PANNEAU = "#panneau-microalbert { border-radius: 1rem; }"
