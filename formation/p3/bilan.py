"""Couche métier du mini-projet d’architecture."""
import math
from statistics import median


def resumer(saisie: str | None, mesure: str) -> tuple[float | None, str]:
    if saisie is None:
        return None, "Entrez entre 1 et 30 valeurs."
    if len(saisie) > 400:
        return None, "Saisie trop longue."
    champs = saisie.split()
    if not 1 <= len(champs) <= 30:
        return None, "Entrez entre 1 et 30 valeurs."
    try:
        valeurs = [float(champ.replace(",", ".")) for champ in champs]
    except ValueError:
        return None, "Chaque valeur doit être un nombre."
    if any(not math.isfinite(v) or abs(v) > 1e6 for v in valeurs):
        return None, "Valeur hors limites."
    if mesure == "Médiane":
        resultat = float(median(valeurs))
    elif mesure == "Étendue":
        resultat = max(valeurs) - min(valeurs)
    else:
        return None, "Mesure inconnue."
    return resultat, f"{mesure} de {len(valeurs)} valeurs fictives."
