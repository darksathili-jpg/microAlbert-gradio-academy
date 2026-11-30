"""Calcul du carré et validation à la frontière de l'interface."""
import math


def carre(nombre: float) -> float:
    """Renvoyer le carré d'un nombre fini si le résultat reste fini."""
    if not math.isfinite(nombre):
        raise ValueError("Saisissez un nombre fini.")
    resultat = nombre * nombre
    if not math.isfinite(resultat):
        raise ValueError("Le carré dépasse la capacité de calcul.")
    return resultat


def lire_nombre(saisie: str | None) -> float:
    """Lire un nombre écrit avec un point ou une virgule décimale."""
    if saisie is None or not saisie.strip():
        raise ValueError("Saisissez un nombre.")
    try:
        nombre = float(saisie.strip().replace(",", "."))
    except ValueError as erreur:
        raise ValueError("Saisissez un nombre, par exemple 2,5.") from erreur
    if not math.isfinite(nombre):
        raise ValueError("Saisissez un nombre fini.")
    return nombre


def calculer_carre(saisie: str | None) -> str:
    """Transformer une saisie en résultat affichable."""
    try:
        resultat = carre(lire_nombre(saisie))
    except ValueError as erreur:
        return str(erreur)
    return str(resultat)
