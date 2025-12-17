"""
Module de détection des territoires par analyse de couleur.
TODO: Implémenter la segmentation par couleur et détection de blobs.
"""

import cv2
import numpy as np
from typing import List, Dict, Tuple


class Territory:
    """Représente un territoire détecté sur la map."""

    def __init__(self, color: str, contour: np.ndarray, center: Tuple[int, int]):
        self.color = color
        self.contour = contour
        self.center = center
        self.troops = None
        self.owner = None

    def __repr__(self):
        return f"Territory(color={self.color}, center={self.center}, troops={self.troops})"


def detect_territories(screenshot: np.ndarray) -> List[Territory]:
    """
    Détecte les territoires sur la map en analysant les couleurs.

    Args:
        screenshot: Image capturée du jeu

    Returns:
        Liste des territoires détectés
    """
    # TODO: Implémenter
    # 1. Convertir BGR ’ HSV
    # 2. Définir les plages de couleurs pour chaque joueur
    # 3. Créer des masques pour chaque couleur
    # 4. Trouver les contours/blobs dans chaque masque
    # 5. Créer un objet Territory pour chaque blob
    return []


def get_color_ranges() -> Dict[str, Tuple[np.ndarray, np.ndarray]]:
    """
    Retourne les plages HSV pour chaque couleur de joueur.

    Returns:
        Dictionnaire {nom_couleur: (hsv_min, hsv_max)}
    """
    # TODO: Définir les plages HSV pour les couleurs communes dans Risk
    return {
        'red': (np.array([0, 100, 100]), np.array([10, 255, 255])),
        'blue': (np.array([100, 100, 100]), np.array([130, 255, 255])),
        'green': (np.array([40, 100, 100]), np.array([80, 255, 255])),
        'yellow': (np.array([20, 100, 100]), np.array([40, 255, 255])),
        # Ajouter plus de couleurs selon le jeu
    }
