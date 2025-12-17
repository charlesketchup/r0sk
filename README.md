# Risk: Global Domination - Assistant Stratégique

Un assistant stratégique en temps réel pour le jeu Risk: Global Domination sur Steam. Cet outil analyse l'état du jeu et affiche des conseils stratégiques via un overlay transparent.

## Fonctionnalités

- 🎯 **Overlay transparent** : Affichage des conseils par-dessus le jeu
- ⌨️ **Hotkey global** : Appuyez sur F1 pour déclencher l'analyse (même quand le jeu a le focus)
- 📸 **Capture automatique** : Screenshot et analyse de l'état du jeu
- 🔍 **Vision par ordinateur** : Détection des territoires par couleur et OCR des troupes
- 🧠 **Moteur stratégique** : Suggestions de placement, attaques et fortifications
- 📊 **Calcul de probabilités** : Estimation des chances de victoire au combat

## Installation

### Prérequis

- Python 3.8 ou supérieur
- Tesseract OCR installé sur votre système

#### Installation de Tesseract

**Windows:**
```bash
# Téléchargez et installez depuis:
# https://github.com/UB-Mannheim/tesseract/wiki
# Ajoutez le chemin d'installation à votre PATH
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**Linux (Arch):**
```bash
sudo pacman -S tesseract
```

### Installation du projet

1. Clonez le dépôt :
```bash
git clone <votre-repo>
cd r0sk
```

2. Créez un environnement virtuel (recommandé) :
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

1. Lancez Risk: Global Domination en mode plein écran ou fenêtré
2. Démarrez l'assistant :
```bash
python -m risk_assistant.main
```
3. L'overlay apparaît en haut à droite de l'écran
4. Pendant votre partie, appuyez sur **F1** pour analyser l'état du jeu
5. Les conseils stratégiques s'affichent dans l'overlay

### Raccourcis clavier

- **F1** : Analyser l'état du jeu et afficher les conseils
- **ESC** : Masquer/afficher l'overlay (à venir)

## Architecture

```
risk_assistant/
├── main.py                    # Point d'entrée, boucle principale
├── capture.py                 # Gestion capture d'écran
├── vision/
│   ├── ocr.py                # Extraction nombres de troupes
│   ├── color_detection.py    # Détection territoires par couleur
│   └── map_analyzer.py       # Analyse topologie de la map
├── strategy/
│   ├── combat_calculator.py  # Probabilités de victoire
│   ├── decision_engine.py    # Moteur de décision stratégique
│   └── advice_generator.py   # Génération conseils textuels
└── ui/
    └── overlay.py            # Interface overlay transparent
```

## Comment ça fonctionne

### 1. Détection des territoires

L'algorithme utilise la segmentation par couleur :
- Conversion de l'image en espace HSV
- Détection des blobs de couleur (territoires des joueurs)
- Extraction des contours pour identifier chaque territoire

### 2. OCR des troupes

Pour chaque territoire détecté :
- Extraction de la zone centrale
- Pré-traitement (contraste, binarisation)
- OCR avec Tesseract configuré pour les chiffres

### 3. Analyse stratégique

Le moteur évalue plusieurs critères :
- **Complétion de continents** : Bonus de renforts
- **Probabilités de combat** : Simulation Monte Carlo des dés
- **Vulnérabilité** : Nombre de frontières exposées
- **Opportunités** : Territoires faibles adjacents

### 4. Système de scoring

Chaque action possible (attaque, placement, fortification) reçoit un score :
```python
score = (continent_bonus × 10) + (win_probability × 5) - (exposed_borders × 2)
```

Les meilleures actions sont recommandées à l'utilisateur.

## Configuration

Les paramètres peuvent être ajustés dans `config.py` (à venir) :
- Couleurs des joueurs
- Seuils de détection
- Position de l'overlay
- Niveau de détail des conseils

## Développement

### Tests unitaires
```bash
pytest tests/
```

### Mode debug
```bash
python -m risk_assistant.main --debug
```

Affiche les territoires détectés et les données intermédiaires.

## Limitations connues

- La détection peut être affectée par les effets visuels du jeu
- L'OCR nécessite une résolution minimale pour bien fonctionner
- Les probabilités sont estimatives (simulation Monte Carlo)
- Fonctionne mieux en mode fenêtré avec résolution fixe

## Roadmap

- [ ] Phase 1 : Overlay + Hotkey + Capture (MVP)
- [ ] Phase 2 : Détection territoires par couleur
- [ ] Phase 3 : OCR des troupes
- [ ] Phase 4 : Moteur stratégique basique
- [ ] Phase 5 : Calcul probabilités avancé
- [ ] Phase 6 : Détection automatique de la phase de jeu
- [ ] Phase 7 : Support multi-langues
- [ ] Phase 8 : Mode debug avec visualisation

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Soumettre des pull requests

## License

MIT License - voir le fichier LICENSE pour plus de détails.

## Disclaimer

Cet outil est destiné à un usage éducatif et personnel. Assurez-vous de respecter les conditions d'utilisation de Risk: Global Domination.

## Support

Pour toute question ou problème :
- Ouvrez une issue sur GitHub
- Consultez la documentation

---

**Bon jeu et que la stratégie soit avec vous !** 🎲
