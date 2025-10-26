"""
Dialogues simples utilisant QMessageBox et QFileDialog
"""
from PySide6.QtWidgets import QMessageBox, QFileDialog


def show_info_dialog(parent):
    """Affiche un dialogue d'information"""
    QMessageBox.information(
        parent,
        "Information",
        "Ceci est un dialogue d'information simple."
    )


def show_warning_dialog(parent):
    """Affiche un dialogue d'avertissement"""
    QMessageBox.warning(
        parent,
        "Avertissement",
        "Ceci est un dialogue d'avertissement."
    )


def show_question_dialog(parent):
    """Affiche un dialogue de question et retourne la réponse"""
    reply = QMessageBox.question(
        parent,
        "Question",
        "Voulez-vous continuer?",
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No
    )
    return reply == QMessageBox.StandardButton.Yes


def show_about_dialog(parent):
    """Affiche le dialogue À propos"""
    QMessageBox.about(
        parent,
        "À propos",
        "<h3>Application PySide6</h3>"
        "<p>Version 1.0.0</p>"
        "<p>Une application de démonstration avec PySide6</p>"
        "<p><b>Auteur:</b> Votre Nom</p>"
    )


def open_file_dialog(parent):
    """Ouvre un dialogue de sélection de fichier"""
    file_path, _ = QFileDialog.getOpenFileName(
        parent,
        "Ouvrir un fichier",
        "",
        "Tous les fichiers (*);;Fichiers texte (*.txt);;Fichiers Python (*.py)"
    )
    return file_path


def save_file_dialog(parent):
    """Ouvre un dialogue de sauvegarde de fichier"""
    file_path, _ = QFileDialog.getSaveFileName(
        parent,
        "Sauvegarder le fichier",
        "",
        "Tous les fichiers (*);;Fichiers texte (*.txt)"
    )
    return file_path


def select_folder_dialog(parent):
    """Ouvre un dialogue de sélection de dossier"""
    folder_path = QFileDialog.getExistingDirectory(
        parent,
        "Sélectionner un dossier"
    )
    return folder_path
