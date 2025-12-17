"""
Module OCR pour extraire les nombres de troupes sur les territoires.
TODO: Implémenter l'extraction OCR avec pytesseract.
"""

import cv2
import numpy as np
from typing import Optional


def extract_troop_number(territory_image: np.ndarray) -> Optional[int]:
    """
    Extrait le nombre de troupes d'une image de territoire.

    Args:
        territory_image: Image de la zone centrale du territoire

    Returns:
        Nombre de troupes ou None si non détecté
    """
    # TODO: Implémenter
    # 1. Pré-traitement: conversion en niveaux de gris
    # 2. Binarisation / augmentation du contraste
    # 3. OCR avec pytesseract configuré pour chiffres uniquement
    # 4. Validation et parsing du résultat
    pass


def preprocess_for_ocr(image: np.ndarray) -> np.ndarray:
    """
    Pré-traite une image pour améliorer la précision de l'OCR.

    Args:
        image: Image source

    Returns:
        Image pré-traitée
    """
    # TODO: Implémenter
    # - Conversion en niveaux de gris
    # - Augmentation du contraste
    # - Binarisation (threshold)
    # - Réduction du bruit
    pass
