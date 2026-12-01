"""Formules de référence du lot B."""
import math


def echantillon(a: float, b: float, n: int) -> list[float]:
    """
    >>> echantillon(-2, 2, 3)
    [-2.0, 0.0, 2.0]
    >>> echantillon(2, 2, 3)
    Traceback (most recent call last):
    ...
    ValueError: Domaine invalide.
    """
    if not math.isfinite(a) or not math.isfinite(b) or a >= b or not 2 <= n <= 101:
        raise ValueError("Domaine invalide.")
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def nombre_inverse(intensites: list[int], seuil: int) -> int:
    """
    >>> nombre_inverse([0, 127, 128, 255], 128)
    2
    """
    return sum(intensite < seuil for intensite in intensites)
