# Application PySide6

Application de base avec PySide6 pour Windows incluant une fenêtre principale, un menu et plusieurs types de dialogues.

## Structure du Projet

```
ap-bexio/
├── src/
│   ├── __init__.py
│   ├── main.py                 # Point d'entrée de l'application
│   ├── main_window.py          # Fenêtre principale avec menu
│   ├── dialogs/
│   │   ├── __init__.py
│   │   ├── simple_dialog.py    # Dialogues simples (info, warning, file dialogs)
│   │   ├── form_dialog.py      # Dialogues avec formulaires
│   │   └── custom_dialog.py    # Dialogue personnalisé avancé
│   └── widgets/                # Pour vos widgets personnalisés (vide pour l'instant)
├── requirements.txt            # Dépendances Python
└── README.md                   # Ce fichier
```

## Installation

### Prérequis

- Python 3.8 ou supérieur
- pip

### Installation des dépendances

```bash
pip install -r requirements.txt
```

Ou directement:

```bash
pip install PySide6
```

## Lancement de l'Application

```bash
cd src
python main.py
```

## Fonctionnalités

### Fenêtre Principale

La fenêtre principale (`MainWindow`) inclut:

- **Barre de menu** avec trois menus:
  - **Fichier**: Nouveau, Ouvrir, Quitter
  - **Edition**: Paramètres
  - **Aide**: À propos

- **Zone centrale** avec:
  - Titre et description
  - Boutons pour ouvrir différents types de dialogues

- **Barre de statut** en bas pour afficher des messages

### Types de Dialogues

#### 1. Dialogues Simples (`simple_dialog.py`)

Utilise `QMessageBox` et `QFileDialog` pour:
- Afficher des informations
- Afficher des avertissements
- Poser des questions (Oui/Non)
- Dialogue "À propos"
- Ouvrir un fichier
- Sauvegarder un fichier
- Sélectionner un dossier

#### 2. Dialogue Formulaire (`form_dialog.py`)

Deux dialogues avec formulaires:
- `SettingsDialog`: Formulaire de paramètres complet avec:
  - Champ texte (nom)
  - SpinBox (âge)
  - Email
  - ComboBox (catégorie)
  - CheckBox (actif)

- `FormDialog`: Formulaire simple générique

#### 3. Dialogue Personnalisé (`custom_dialog.py`)

Dialogue avancé démontrant plusieurs widgets:
- Radio buttons groupés
- Slider avec valeur dynamique
- Barre de progression synchronisée avec le slider
- Zone de texte pour des notes
- Boutons OK/Annuler

## Personnalisation

### Ajouter un Nouveau Dialogue

1. Créer un nouveau fichier dans `src/dialogs/`
2. Créer une classe héritant de `QDialog`
3. Implémenter l'interface utilisateur dans `__init__()`
4. Importer et utiliser dans `main_window.py`

Exemple:

```python
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel

class MonDialogue(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Mon Dialogue")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Contenu du dialogue"))
        self.setLayout(layout)
```

### Modifier le Menu

Éditer la méthode `_create_menu()` dans `src/main_window.py` pour:
- Ajouter de nouveaux menus
- Ajouter des actions
- Définir des raccourcis clavier

### Modifier la Page Principale

Éditer la méthode `_create_central_widget()` dans `src/main_window.py` pour modifier le contenu de la fenêtre principale.

## Style et Thème

L'application utilise le style "Fusion" par défaut. Pour changer:

```python
# Dans src/main.py
app.setStyle("Windows")  # ou "WindowsVista", "Fusion", etc.
```

## Développement

### Ajouter des Widgets Personnalisés

Créer vos widgets personnalisés dans le dossier `src/widgets/`.

### Bonnes Pratiques

- Utiliser des signaux et slots pour la communication entre composants
- Séparer la logique métier de l'interface utilisateur
- Utiliser des layouts pour une interface responsive
- Documenter vos fonctions et classes

## Ressources

- [Documentation PySide6](https://doc.qt.io/qtforpython-6/)
- [Qt Documentation](https://doc.qt.io/)
- [PySide6 Examples](https://doc.qt.io/qtforpython-6/examples/index.html)

## Licence

À définir selon vos besoins.
