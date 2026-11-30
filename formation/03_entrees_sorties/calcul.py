"""Validation et statistiques de petites listes numériques."""
import math
from statistics import mean, median

MAX_VALEURS = 100
MAX_SAISIE = 3000


def lire_liste(saisie: str | None) -> list[float]:
    if not saisie or not saisie.strip():
        raise ValueError("Saisissez au moins un nombre.")
    if len(saisie) > MAX_SAISIE:
        raise ValueError("La saisie dépasse 3000 caractères.")
    morceaux = saisie.split()
    if len(morceaux) > MAX_VALEURS:
        raise ValueError("Saisissez au plus 100 nombres.")
    try:
        valeurs = [float(morceau.replace(",", ".")) for morceau in morceaux]
    except ValueError as erreur:
        raise ValueError("Séparez les nombres par des espaces.") from erreur
    if any(not math.isfinite(valeur) for valeur in valeurs):
        raise ValueError("Utilisez des nombres finis.")
    if any(abs(valeur) > 1e9 for valeur in valeurs):
        raise ValueError("Chaque nombre doit être compris entre −1 et +1 milliard.")
    return valeurs


def resumer(saisie: str | None, mesure: str) -> tuple[int | None, float | None, str]:
    try:
        valeurs = lire_liste(saisie)
        if mesure == "Moyenne":
            resultat = mean(valeurs)
        elif mesure == "Médiane":
            resultat = median(valeurs)
        else:
            raise ValueError("Choisissez une mesure proposée.")
    except ValueError as erreur:
        return None, None, str(erreur)
    return len(valeurs), resultat, f"{mesure} calculée."
