"""
Point d'entrée de l'application PySide6
"""
import sys
from PySide6.QtWidgets import QApplication
from main_window import MainWindow


def main():
    """Fonction principale de l'application"""
    app = QApplication(sys.argv)

    # Configurer le style de l'application (optionnel)
    app.setStyle("Fusion")

    # Créer et afficher la fenêtre principale
    window = MainWindow()
    window.show()

    # Démarrer la boucle d'événements
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
