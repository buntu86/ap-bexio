"""
Fenêtre principale de l'application
"""
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QLabel, QPushButton, QMenuBar, QStatusBar
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction


class MainWindow(QMainWindow):
    """Fenêtre principale de l'application"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Application PySide6")
        self.setGeometry(100, 100, 800, 600)

        # Créer le menu
        self._create_menu()

        # Créer le widget central
        self._create_central_widget()

        # Créer la barre de statut
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Prêt")

    def _create_menu(self):
        """Créer la barre de menu"""
        menubar = self.menuBar()

        # Menu Fichier
        file_menu = menubar.addMenu("&Fichier")

        new_action = QAction("&Nouveau", self)
        new_action.setShortcut("Ctrl+N")
        new_action.setStatusTip("Créer un nouveau fichier")
        new_action.triggered.connect(self.on_new)
        file_menu.addAction(new_action)

        open_action = QAction("&Ouvrir", self)
        open_action.setShortcut("Ctrl+O")
        open_action.setStatusTip("Ouvrir un fichier")
        open_action.triggered.connect(self.on_open)
        file_menu.addAction(open_action)

        file_menu.addSeparator()

        exit_action = QAction("&Quitter", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.setStatusTip("Quitter l'application")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Menu Edition
        edit_menu = menubar.addMenu("&Edition")

        settings_action = QAction("&Paramètres", self)
        settings_action.setStatusTip("Ouvrir les paramètres")
        settings_action.triggered.connect(self.on_settings)
        edit_menu.addAction(settings_action)

        # Menu Aide
        help_menu = menubar.addMenu("&Aide")

        about_action = QAction("À &propos", self)
        about_action.setStatusTip("À propos de l'application")
        about_action.triggered.connect(self.on_about)
        help_menu.addAction(about_action)

    def _create_central_widget(self):
        """Créer le widget central"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Titre
        title_label = QLabel("Bienvenue dans l'application PySide6")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin: 20px;")
        layout.addWidget(title_label)

        # Description
        desc_label = QLabel("Cette application démontre une structure de base avec menu et dialogues.")
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)

        # Boutons pour ouvrir les dialogues
        btn_simple_dialog = QPushButton("Ouvrir dialogue simple")
        btn_simple_dialog.clicked.connect(self.on_open_simple_dialog)
        layout.addWidget(btn_simple_dialog)

        btn_form_dialog = QPushButton("Ouvrir dialogue formulaire")
        btn_form_dialog.clicked.connect(self.on_open_form_dialog)
        layout.addWidget(btn_form_dialog)

        btn_custom_dialog = QPushButton("Ouvrir dialogue personnalisé")
        btn_custom_dialog.clicked.connect(self.on_open_custom_dialog)
        layout.addWidget(btn_custom_dialog)

        layout.addStretch()

    # Slots pour les actions du menu
    def on_new(self):
        """Action Nouveau"""
        self.statusBar.showMessage("Nouveau fichier", 3000)
        # Implémenter la logique ici

    def on_open(self):
        """Action Ouvrir"""
        from dialogs.simple_dialog import open_file_dialog
        file_path = open_file_dialog(self)
        if file_path:
            self.statusBar.showMessage(f"Fichier ouvert: {file_path}", 3000)

    def on_settings(self):
        """Action Paramètres"""
        from dialogs.form_dialog import SettingsDialog
        dialog = SettingsDialog(self)
        if dialog.exec():
            settings = dialog.get_settings()
            self.statusBar.showMessage(f"Paramètres sauvegardés: {settings}", 3000)

    def on_about(self):
        """Action À propos"""
        from dialogs.simple_dialog import show_about_dialog
        show_about_dialog(self)

    # Slots pour les boutons
    def on_open_simple_dialog(self):
        """Ouvrir un dialogue simple"""
        from dialogs.simple_dialog import show_info_dialog
        show_info_dialog(self)

    def on_open_form_dialog(self):
        """Ouvrir un dialogue formulaire"""
        from dialogs.form_dialog import show_form_dialog
        result = show_form_dialog(self)
        if result:
            self.statusBar.showMessage(f"Formulaire validé: {result}", 3000)

    def on_open_custom_dialog(self):
        """Ouvrir un dialogue personnalisé"""
        from dialogs.custom_dialog import CustomDialog
        dialog = CustomDialog(self)
        if dialog.exec():
            self.statusBar.showMessage("Dialogue personnalisé validé", 3000)
