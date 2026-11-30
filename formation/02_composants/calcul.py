"""Convertisseur Celsius et validation des bornes du laboratoire."""
import math


def valider_celsius(celsius: float | None) -> float:
    if celsius is None or not math.isfinite(celsius):
        raise ValueError("Saisissez une température finie.")
    if not -273.15 <= celsius <= 1000:
        raise ValueError("Saisissez une température entre −273,15 et 1000 °C.")
    return celsius


def fahrenheit(celsius: float | None) -> float:
    return round(valider_celsius(celsius) * 9 / 5 + 32, 2)


def convertir(celsius: float | None) -> tuple[float | None, str]:
    try:
        return fahrenheit(celsius), "Conversion effectuée."
    except ValueError as erreur:
        return None, str(erreur)
