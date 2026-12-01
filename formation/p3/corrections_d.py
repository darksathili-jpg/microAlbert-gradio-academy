"""Corrections testables pour les limites du lot D."""
from statistics import mean


def duree_pcm_mono16(octets: int, taux: int) -> float:
    """
    >>> duree_pcm_mono16(1600, 8000)
    0.1
    """
    if octets < 0 or octets % 2 or taux <= 0:
        raise ValueError("Format PCM invalide.")
    return (octets // 2) / taux


def moyenne(valeurs: list[float]) -> float:
    """
    >>> moyenne([2, 4, 9])
    5
    """
    return mean(valeurs)
