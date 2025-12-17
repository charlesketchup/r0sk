"""
Calculateur de probabilités de combat pour Risk.
TODO: Implémenter les calculs de probabilités basés sur les règles de Risk.
"""

import random
from typing import Tuple


def calculate_win_probability(attacker_troops: int, defender_troops: int,
                               simulations: int = 10000) -> float:
    """
    Calcule la probabilité de victoire de l'attaquant via simulation Monte Carlo.

    Args:
        attacker_troops: Nombre de troupes de l'attaquant
        defender_troops: Nombre de troupes du défenseur
        simulations: Nombre de simulations à effectuer

    Returns:
        Probabilité de victoire (0.0 à 1.0)
    """
    # TODO: Implémenter la simulation Monte Carlo
    # Règles Risk:
    # - Attaquant lance jusqu'à 3 dés (min 2 troupes pour attaquer)
    # - Défenseur lance jusqu'à 2 dés
    # - On compare les dés les plus élevés
    # - En cas d'égalité, le défenseur gagne
    return 0.5  # Placeholder


def simulate_single_battle(attacker_troops: int, defender_troops: int) -> Tuple[int, int]:
    """
    Simule un seul combat jusqu'à la victoire d'un camp.

    Args:
        attacker_troops: Troupes de l'attaquant
        defender_troops: Troupes du défenseur

    Returns:
        (troupes_attaquant_restantes, troupes_defenseur_restantes)
    """
    # TODO: Implémenter
    # Simuler les jets de dés jusqu'à ce qu'un camp n'ait plus de troupes
    pass


def roll_dice(num_dice: int) -> list:
    """
    Lance un nombre de dés à 6 faces.

    Args:
        num_dice: Nombre de dés à lancer

    Returns:
        Liste des résultats triés par ordre décroissant
    """
    dice = [random.randint(1, 6) for _ in range(num_dice)]
    return sorted(dice, reverse=True)


def get_attacker_dice_count(troops: int) -> int:
    """Retourne le nombre de dés que l'attaquant peut lancer."""
    if troops >= 4:
        return 3
    elif troops == 3:
        return 2
    else:
        return 1


def get_defender_dice_count(troops: int) -> int:
    """Retourne le nombre de dés que le défenseur peut lancer."""
    return min(troops, 2)
