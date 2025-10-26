"""
Dialogue personnalisé avec mise en page avancée
"""
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QGroupBox, QRadioButton,
    QSlider, QProgressBar
)
from PySide6.QtCore import Qt


class CustomDialog(QDialog):
    """Dialogue personnalisé avec plusieurs widgets"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Dialogue Personnalisé")
        self.setModal(True)
        self.resize(500, 400)

        # Layout principal
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # Titre
        title = QLabel("Dialogue Personnalisé")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        main_layout.addWidget(title)

        # Description
        description = QLabel("Ce dialogue démontre différents widgets PySide6")
        description.setWordWrap(True)
        main_layout.addWidget(description)

        # Groupe de radio buttons
        radio_group = QGroupBox("Choisir une option")
        radio_layout = QVBoxLayout()

        self.radio1 = QRadioButton("Option 1")
        self.radio1.setChecked(True)
        radio_layout.addWidget(self.radio1)

        self.radio2 = QRadioButton("Option 2")
        radio_layout.addWidget(self.radio2)

        self.radio3 = QRadioButton("Option 3")
        radio_layout.addWidget(self.radio3)

        radio_group.setLayout(radio_layout)
        main_layout.addWidget(radio_group)

        # Slider avec label
        slider_layout = QHBoxLayout()
        slider_label = QLabel("Valeur:")
        slider_layout.addWidget(slider_label)

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(50)
        self.slider.valueChanged.connect(self.on_slider_changed)
        slider_layout.addWidget(self.slider)

        self.slider_value_label = QLabel("50")
        slider_layout.addWidget(self.slider_value_label)

        main_layout.addLayout(slider_layout)

        # Barre de progression
        progress_layout = QVBoxLayout()
        progress_label = QLabel("Progression:")
        progress_layout.addWidget(progress_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(50)
        progress_layout.addWidget(self.progress_bar)

        main_layout.addLayout(progress_layout)

        # Zone de texte
        text_label = QLabel("Notes:")
        main_layout.addWidget(text_label)

        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Entrez vos notes ici...")
        self.text_edit.setMaximumHeight(100)
        main_layout.addWidget(self.text_edit)

        # Boutons en bas
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.ok_button = QPushButton("OK")
        self.ok_button.clicked.connect(self.accept)
        button_layout.addWidget(self.ok_button)

        self.cancel_button = QPushButton("Annuler")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)

        main_layout.addLayout(button_layout)

    def on_slider_changed(self, value):
        """Met à jour le label et la barre de progression quand le slider change"""
        self.slider_value_label.setText(str(value))
        self.progress_bar.setValue(value)

    def get_selected_option(self):
        """Retourne l'option radio sélectionnée"""
        if self.radio1.isChecked():
            return "Option 1"
        elif self.radio2.isChecked():
            return "Option 2"
        else:
            return "Option 3"

    def get_values(self):
        """Retourne toutes les valeurs du dialogue"""
        return {
            "option": self.get_selected_option(),
            "slider_value": self.slider.value(),
            "notes": self.text_edit.toPlainText()
        }
