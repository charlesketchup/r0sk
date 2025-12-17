"""
Overlay transparent pour afficher les conseils stratégiques par-dessus le jeu.
"""

import tkinter as tk
from tkinter import font as tkfont
import threading


class StrategyOverlay:
    """
    Fenêtre overlay semi-transparente affichée en haut-droite de l'écran.
    """

    def __init__(self):
        self.root = None
        self.text_widget = None
        self.visible = True
        self._setup_window()

    def _setup_window(self):
        """Configure la fenêtre overlay."""
        self.root = tk.Tk()
        self.root.title("Risk Assistant")

        # Configuration de la transparence et du style
        self.root.attributes('-alpha', 0.85)  # Semi-transparent
        self.root.attributes('-topmost', True)  # Toujours au-dessus

        # Supprimer les bordures de fenêtre (optionnel, commenté pour l'instant)
        # self.root.overrideredirect(True)

        # Couleur de fond sombre
        bg_color = '#1e1e2e'
        self.root.configure(bg=bg_color)

        # Dimensions et positionnement (haut-droite)
        width = 400
        height = 500
        screen_width = self.root.winfo_screenwidth()
        x = screen_width - width - 20  # 20px de marge à droite
        y = 20  # 20px de marge en haut

        self.root.geometry(f'{width}x{height}+{x}+{y}')

        # Frame principal avec padding
        main_frame = tk.Frame(self.root, bg=bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Titre
        title_font = tkfont.Font(family='Courier', size=14, weight='bold')
        title_label = tk.Label(
            main_frame,
            text="=¡ RISK ASSISTANT",
            font=title_font,
            bg=bg_color,
            fg='#89dceb',
            anchor='w'
        )
        title_label.pack(fill=tk.X, pady=(0, 5))

        # Ligne de séparation
        separator = tk.Label(
            main_frame,
            text="" * 40,
            bg=bg_color,
            fg='#45475a',
            anchor='w'
        )
        separator.pack(fill=tk.X, pady=(0, 10))

        # Zone de texte pour les conseils
        text_font = tkfont.Font(family='Courier', size=10)
        self.text_widget = tk.Text(
            main_frame,
            font=text_font,
            bg='#2b2b3c',
            fg='#cdd6f4',
            relief=tk.FLAT,
            wrap=tk.WORD,
            padx=10,
            pady=10,
            state=tk.DISABLED,  # En lecture seule
            highlightthickness=0
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True)

        # Configuration des tags pour le formatage
        self.text_widget.tag_configure('emoji', font=text_font)
        self.text_widget.tag_configure('section', foreground='#f9e2af', font=(text_font.actual('family'), 11, 'bold'))
        self.text_widget.tag_configure('advice', foreground='#a6e3a1')
        self.text_widget.tag_configure('percentage', foreground='#fab387')
        self.text_widget.tag_configure('hint', foreground='#6c7086', font=(text_font.actual('family'), 9, 'italic'))

        # Footer
        footer_label = tk.Label(
            main_frame,
            text="[F1 pour actualiser]",
            font=tkfont.Font(family='Courier', size=9, slant='italic'),
            bg=bg_color,
            fg='#6c7086',
            anchor='center'
        )
        footer_label.pack(fill=tk.X, pady=(10, 0))

        # Message initial
        self.update_advice("En attente d'analyse...\n\nAppuyez sur F1 pour analyser l'état du jeu.")

    def update_advice(self, advice_text: str):
        """
        Met à jour le texte des conseils affichés.

        Args:
            advice_text: Texte à afficher (peut contenir des emojis)
        """
        def _update():
            self.text_widget.config(state=tk.NORMAL)
            self.text_widget.delete(1.0, tk.END)
            self.text_widget.insert(1.0, advice_text)
            self.text_widget.config(state=tk.DISABLED)

        # S'assurer que la mise à jour se fait dans le thread UI
        if self.root:
            self.root.after(0, _update)

    def toggle_visibility(self):
        """Affiche ou masque l'overlay."""
        if self.visible:
            self.root.withdraw()
            self.visible = False
        else:
            self.root.deiconify()
            self.visible = True

    def run(self):
        """Lance la boucle principale de l'overlay."""
        if self.root:
            self.root.mainloop()

    def destroy(self):
        """Ferme l'overlay proprement."""
        if self.root:
            self.root.quit()
            self.root.destroy()


def format_advice(advice_data: dict) -> str:
    """
    Formate les données de conseil en texte lisible.

    Args:
        advice_data: Dictionnaire contenant les conseils
            {
                'placement': [{'territory': 'Brazil', 'troops': 8}],
                'attacks': [{'from': 'Brazil', 'to': 'Venezuela', 'probability': 0.87}],
                'fortification': [{'territory': 'Argentina', 'reason': 'frontière exposée'}]
            }

    Returns:
        Texte formaté pour l'overlay
    """
    lines = []

    # Section placement
    if advice_data.get('placement'):
        lines.append("<¯ PLACEMENT")
        for item in advice_data['placement']:
            lines.append(f"’ +{item['troops']} armées en {item['territory']}")
        lines.append("")

    # Section attaques
    if advice_data.get('attacks'):
        lines.append("” ATTAQUES RECOMMANDÉES")
        for item in advice_data['attacks']:
            prob = int(item['probability'] * 100)
            lines.append(f"’ {item['to']} depuis {item['from']} ({prob}%)")
        lines.append("")

    # Section fortification
    if advice_data.get('fortification'):
        lines.append("=á FORTIFICATION")
        for item in advice_data['fortification']:
            lines.append(f"’ Renforcer {item['territory']} ({item['reason']})")
        lines.append("")

    # Message si aucun conseil
    if not lines:
        return "Aucun conseil disponible pour le moment.\n\nCapturez l'écran avec F1 pour analyser."

    return "\n".join(lines)


# Fonction de test pour développement
if __name__ == "__main__":
    # Test de l'overlay avec des données factices
    overlay = StrategyOverlay()

    # Simuler une mise à jour après 2 secondes
    def update_test():
        test_advice = {
            'placement': [
                {'territory': 'Brésil', 'troops': 8}
            ],
            'attacks': [
                {'from': 'Brésil', 'to': 'Venezuela', 'probability': 0.87},
                {'from': 'Argentine', 'to': 'Pérou', 'probability': 0.72}
            ],
            'fortification': [
                {'territory': 'Argentine', 'reason': 'frontière exposée'}
            ]
        }
        formatted = format_advice(test_advice)
        overlay.update_advice(formatted)

    overlay.root.after(2000, update_test)
    overlay.run()
