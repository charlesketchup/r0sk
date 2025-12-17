"""
Générateur de conseils textuels pour l'utilisateur.
TODO: Implémenter la génération de conseils formatés.
"""

from typing import Dict, List


def format_strategic_advice(recommendations: Dict[str, List[Dict]]) -> str:
    """
    Formate les recommandations en texte lisible pour l'overlay.

    Args:
        recommendations: Dictionnaire de recommandations du decision_engine

    Returns:
        Texte formaté prêt à être affiché
    """
    # TODO: Implémenter
    # Cette fonction sera similaire à format_advice dans overlay.py
    # mais avec plus de détails et d'explications
    return "Conseils stratégiques en cours de développement..."


def explain_reasoning(decision) -> str:
    """
    Génère une explication pour une décision stratégique.

    Args:
        decision: Objet StrategyDecision

    Returns:
        Explication textuelle du raisonnement
    """
    # TODO: Implémenter
    # Exemples:
    # "Attaquer Venezuela vous donnera le contrôle de l'Amérique du Sud (+2 renforts/tour)"
    # "Argentine est vulnérable avec 3 frontières exposées"
    pass


def prioritize_advice(recommendations: Dict[str, List[Dict]], limit: int = 5) -> Dict:
    """
    Priorise et limite le nombre de conseils affichés.

    Args:
        recommendations: Toutes les recommandations
        limit: Nombre maximum de conseils par catégorie

    Returns:
        Recommandations filtrées et priorisées
    """
    # TODO: Implémenter
    # Ne garder que les N meilleurs conseils de chaque catégorie
    return recommendations
