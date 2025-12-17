"""
Module de capture d'�cran pour analyser le jeu Risk.
"""

import mss
import numpy as np
from PIL import Image
from typing import Optional, Tuple
import time


class ScreenCapture:
    """
    G�re la capture d'�cran du jeu Risk.
    """

    def __init__(self):
        self.sct = mss.mss()
        self.last_capture = None
        self.last_capture_time = None

    def capture_fullscreen(self) -> np.ndarray:
        """
        Capture l'�cran entier.

        Returns:
            Image captur�e sous forme de numpy array (BGR format pour OpenCV)
        """
        # Capturer le moniteur principal
        monitor = self.sct.monitors[1]  # monitors[0] = tous les �crans, monitors[1] = �cran principal

        screenshot = self.sct.grab(monitor)

        # Convertir en numpy array
        img = np.array(screenshot)

        # Convertir de BGRA � BGR (format OpenCV)
        img = img[:, :, :3]

        # mss capture en BGRA, on veut BGR pour OpenCV
        # En fait mss donne BGRA donc on prend juste les 3 premiers canaux
        img = np.array(screenshot)[:, :, :3]

        self.last_capture = img
        self.last_capture_time = time.time()

        return img

    def capture_window(self, window_title: str = "Risk") -> Optional[np.ndarray]:
        """
        Capture une fen�tre sp�cifique par son titre.

        Args:
            window_title: Titre de la fen�tre � capturer

        Returns:
            Image captur�e ou None si la fen�tre n'est pas trouv�e
        """
        # Note: mss ne g�re pas directement la capture de fen�tre par titre
        # Pour l'instant, on capture l'�cran entier
        # TODO: Impl�menter la d�tection de fen�tre avec pygetwindow ou similaire
        return self.capture_fullscreen()

    def capture_region(self, x: int, y: int, width: int, height: int) -> np.ndarray:
        """
        Capture une r�gion sp�cifique de l'�cran.

        Args:
            x, y: Coordonn�es du coin sup�rieur gauche
            width, height: Dimensions de la r�gion

        Returns:
            Image captur�e de la r�gion
        """
        monitor = {
            "top": y,
            "left": x,
            "width": width,
            "height": height
        }

        screenshot = self.sct.grab(monitor)
        img = np.array(screenshot)[:, :, :3]

        return img

    def save_screenshot(self, filename: str = "screenshot.png"):
        """
        Sauvegarde la derni�re capture dans un fichier.

        Args:
            filename: Nom du fichier de destination
        """
        if self.last_capture is not None:
            # Convertir BGR en RGB pour PIL
            img_rgb = self.last_capture[:, :, ::-1]
            pil_img = Image.fromarray(img_rgb)
            pil_img.save(filename)
            print(f"Screenshot sauvegard�: {filename}")
        else:
            print("Aucune capture � sauvegarder")

    def get_screen_size(self) -> Tuple[int, int]:
        """
        Obtient les dimensions de l'�cran principal.

        Returns:
            (width, height) de l'�cran
        """
        monitor = self.sct.monitors[1]
        return monitor["width"], monitor["height"]

    def close(self):
        """Ferme les ressources."""
        if self.sct:
            self.sct.close()


# Fonction de test
if __name__ == "__main__":
    import cv2

    print("Test du module de capture d'�cran")
    print("-" * 50)

    capture = ScreenCapture()

    # Obtenir les dimensions de l'�cran
    width, height = capture.get_screen_size()
    print(f"Dimensions de l'�cran: {width}x{height}")

    # Capturer l'�cran
    print("\nCapture de l'�cran dans 3 secondes...")
    time.sleep(3)

    img = capture.capture_fullscreen()
    print(f"Image capturée: {img.shape}")

    # Sauvegarder
    capture.save_screenshot("test_capture.png")

    # Afficher (optionnel, n�cessite un environnement graphique)
    try:
        # Redimensionner pour l'affichage
        display_img = cv2.resize(img, (800, 600))
        cv2.imshow("Capture", display_img)
        cv2.waitKey(5000)  # Afficher pendant 5 secondes
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"Impossible d'afficher l'image: {e}")

    capture.close()
    print("\nTest termin�!")
