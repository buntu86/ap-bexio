"""
Dialogue avec formulaire
"""
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit,
    QSpinBox, QCheckBox, QComboBox, QPushButton,
    QHBoxLayout, QDialogButtonBox
)
from PySide6.QtCore import Qt


class SettingsDialog(QDialog):
    """Dialogue de paramètres avec formulaire"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Paramètres")
        self.setModal(True)
        self.resize(400, 300)

        # Créer le layout principal
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # Créer le formulaire
        form_layout = QFormLayout()

        # Champs du formulaire
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Entrez votre nom")
        form_layout.addRow("Nom:", self.name_input)

        self.age_input = QSpinBox()
        self.age_input.setRange(1, 120)
        self.age_input.setValue(25)
        form_layout.addRow("Âge:", self.age_input)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("exemple@email.com")
        form_layout.addRow("Email:", self.email_input)

        self.category_combo = QComboBox()
        self.category_combo.addItems(["Catégorie 1", "Catégorie 2", "Catégorie 3"])
        form_layout.addRow("Catégorie:", self.category_combo)

        self.active_checkbox = QCheckBox()
        self.active_checkbox.setChecked(True)
        form_layout.addRow("Actif:", self.active_checkbox)

        main_layout.addLayout(form_layout)

        # Boutons OK/Annuler
        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        main_layout.addWidget(button_box)

    def get_settings(self):
        """Retourne les valeurs du formulaire"""
        return {
            "name": self.name_input.text(),
            "age": self.age_input.value(),
            "email": self.email_input.text(),
            "category": self.category_combo.currentText(),
            "active": self.active_checkbox.isChecked()
        }


class FormDialog(QDialog):
    """Dialogue générique avec formulaire simple"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Formulaire")
        self.setModal(True)
        self.resize(350, 200)

        # Layout principal
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Formulaire
        form_layout = QFormLayout()

        self.field1 = QLineEdit()
        form_layout.addRow("Champ 1:", self.field1)

        self.field2 = QLineEdit()
        form_layout.addRow("Champ 2:", self.field2)

        layout.addLayout(form_layout)

        # Boutons
        button_layout = QHBoxLayout()

        ok_button = QPushButton("OK")
        ok_button.clicked.connect(self.accept)
        button_layout.addWidget(ok_button)

        cancel_button = QPushButton("Annuler")
        cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(cancel_button)

        layout.addLayout(button_layout)

    def get_values(self):
        """Retourne les valeurs du formulaire"""
        return {
            "field1": self.field1.text(),
            "field2": self.field2.text()
        }


def show_form_dialog(parent):
    """Fonction helper pour afficher le dialogue de formulaire"""
    dialog = FormDialog(parent)
    if dialog.exec():
        return dialog.get_values()
    return None
