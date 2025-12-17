"""
Point d'entrée principal du Risk Assistant.
Orchestre l'overlay, la capture d'écran, et les hotkeys.
"""

import sys
import threading
import time
import keyboard
from .ui.overlay import StrategyOverlay, format_advice
from .capture import ScreenCapture


class RiskAssistant:
    """
    Classe principale qui coordonne tous les composants de l'assistant.
    """

    def __init__(self):
        self.overlay = None
        self.capture = None
        self.running = False
        self.analyzing = False

    def setup(self):
        """Initialise tous les composants."""
        print("<® Initialisation du Risk Assistant...")

        # Initialiser le système de capture
        self.capture = ScreenCapture()
        print(" Système de capture initialisé")

        # Enregistrer le hotkey F1
        keyboard.add_hotkey('f1', self._on_f1_pressed, suppress=True)
        print(" Hotkey F1 enregistré")

        # Créer l'overlay (doit être fait dans le thread principal)
        self.overlay = StrategyOverlay()
        print(" Overlay créé")

        print("\n" + "=" * 50)
        print("Risk Assistant est prêt!")
        print("=" * 50)
        print("\nCommandes:")
        print("  F1  - Analyser l'état du jeu")
        print("  ESC - Quitter l'assistant")
        print("\nL'overlay est affiché en haut-droite de l'écran.")
        print("=" * 50 + "\n")

    def _on_f1_pressed(self):
        """Callback appelé quand F1 est pressé."""
        if self.analyzing:
            print("ó Analyse en cours, veuillez patienter...")
            return

        # Lancer l'analyse dans un thread séparé pour ne pas bloquer l'UI
        thread = threading.Thread(target=self._analyze_game)
        thread.daemon = True
        thread.start()

    def _analyze_game(self):
        """Analyse l'état du jeu et met à jour l'overlay."""
        self.analyzing = True

        try:
            print("\n=ø Capture d'écran en cours...")
            self.overlay.update_advice("ó Analyse en cours...\n\nCapture de l'écran du jeu...")

            # Capturer l'écran
            start_time = time.time()
            screenshot = self.capture.capture_fullscreen()
            capture_time = time.time() - start_time
            print(f" Capture effectuée ({capture_time:.2f}s) - Dimensions: {screenshot.shape}")

            # Pour l'instant, afficher un message de test
            # TODO: Intégrer la détection de territoires et l'analyse stratégique
            self.overlay.update_advice(
                " Capture effectuée!\n\n"
                f"Dimensions: {screenshot.shape[1]}x{screenshot.shape[0]}\n"
                f"Temps de capture: {capture_time:.3f}s\n\n"
                "=§ Analyse en développement...\n\n"
                "Prochaines étapes:\n"
                "- Détection des territoires\n"
                "- OCR des troupes\n"
                "- Génération de conseils\n\n"
                "[Appuyez sur F1 pour re-capturer]"
            )

            # Sauvegarder pour debug (optionnel)
            # self.capture.save_screenshot("debug_screenshot.png")

            print(" Analyse terminée!")

        except Exception as e:
            print(f"L Erreur lors de l'analyse: {e}")
            self.overlay.update_advice(
                f"L Erreur lors de l'analyse:\n\n{str(e)}\n\n"
                "Vérifiez que le jeu est lancé et visible.\n\n"
                "[Appuyez sur F1 pour réessayer]"
            )

        finally:
            self.analyzing = False

    def run(self):
        """Lance l'assistant."""
        self.running = True
        self.setup()

        # Lancer la boucle principale de l'overlay (bloquant)
        try:
            self.overlay.run()
        except KeyboardInterrupt:
            print("\n\n=K Arrêt demandé...")
        finally:
            self.cleanup()

    def cleanup(self):
        """Nettoie les ressources avant de quitter."""
        print("\n>ù Nettoyage des ressources...")

        self.running = False

        # Supprimer les hotkeys
        try:
            keyboard.unhook_all()
            print(" Hotkeys supprimés")
        except:
            pass

        # Fermer la capture
        if self.capture:
            self.capture.close()
            print(" Système de capture fermé")

        # Fermer l'overlay
        if self.overlay:
            try:
                self.overlay.destroy()
                print(" Overlay fermé")
            except:
                pass

        print("\n=K Risk Assistant arrêté. À bientôt!\n")


def main():
    """Point d'entrée du programme."""
    print("\n" + "=" * 50)
    print("RISK: GLOBAL DOMINATION - ASSISTANT STRATÉGIQUE")
    print("=" * 50 + "\n")

    # Vérifier les permissions pour les hotkeys (nécessite root sur Linux)
    try:
        assistant = RiskAssistant()
        assistant.run()
    except Exception as e:
        print(f"\nL Erreur fatale: {e}")
        print("\nSur Linux, vous devez peut-être exécuter avec sudo:")
        print("  sudo python -m risk_assistant.main")
        sys.exit(1)


if __name__ == "__main__":
    main()
