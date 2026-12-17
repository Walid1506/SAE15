"""Statistiques descriptives utilisées pour l'analyse des taux d'occupation."""

from math import sqrt


def moyenneL(liste):
    """Moyenne arithmétique d'une liste de nombres."""
    if not liste:
        raise ValueError("la liste est vide")
    return sum(liste) / len(liste)


def ecarType(liste):
    """Écart type (population) d'une liste de nombres."""
    moyenne = moyenneL(liste)
    variance = sum((x - moyenne) ** 2 for x in liste) / len(liste)
    return sqrt(variance)
