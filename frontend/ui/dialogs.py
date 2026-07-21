"""
Dialog windows for the application
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QMessageBox
)
from PyQt6.QtCore import Qt


class AboutDialog(QDialog):
    """About application dialog"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About AI Image Upscaler 4X")
        self.setModal(True)
        self.setFixedSize(400, 250)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup dialog UI"""
        layout = QVBoxLayout()
        
        title = QLabel("AI Image Upscaler 4X")
        title.setStyleSheet("font-size: 18pt; font-weight: bold;")
        layout.addWidget(title)
        
        version = QLabel("Version 1.0.0")
        layout.addWidget(version)
        
        description = QLabel(
            "A Windows desktop application for upscaling images to 4X resolution "
            "using OpenCV upscaling.\n\n"
            "Features:\n"
            "• 2X, 3X, 4X Image Upscaling\n"
            "• Fast Processing (OpenCV)\n"
            "• Support for PNG and JPG formats\n"
            "• Drag and Drop Support"
        )
        description.setWordWrap(True)
        layout.addWidget(description)
        
        tech_info = QLabel(
            "Backend: Python + OpenCV\n"
            "Frontend: PyQt6\n"
            "Upscaling: OpenCV INTER_CUBIC"
        )
        tech_info.setStyleSheet("color: #666666; font-size: 9pt;")
        layout.addWidget(tech_info)
        
        button_layout = QHBoxLayout()
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.accept)
        button_layout.addStretch()
        button_layout.addWidget(close_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)


def show_error(parent, title: str, message: str):
    """Show error dialog"""
    QMessageBox.critical(parent, title, message)


def show_info(parent, title: str, message: str):
    """Show info dialog"""
    QMessageBox.information(parent, title, message)


def show_success(parent, title: str, message: str):
    """Show success dialog"""
    msg_box = QMessageBox(parent)
    msg_box.setWindowTitle(title)
    msg_box.setText(message)
    msg_box.setIcon(QMessageBox.Icon.Information)
    msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg_box.exec()