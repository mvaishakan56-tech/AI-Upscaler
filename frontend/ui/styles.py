"""
PyQt6 application styling
"""

STYLESHEET = """
QMainWindow {
    background-color: #f5f5f5;
}

QWidget {
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 10pt;
}

QLabel {
    color: #333333;
}

QPushButton {
    background-color: #0078d4;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 16px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #106ebe;
}

QPushButton:pressed {
    background-color: #005a9e;
}

QPushButton:disabled {
    background-color: #cccccc;
    color: #999999;
}

QProgressBar {
    border: 1px solid #cccccc;
    border-radius: 4px;
    background-color: #ffffff;
    height: 20px;
}

QProgressBar::chunk {
    background-color: #0078d4;
    border-radius: 4px;
}

QGroupBox {
    border: 1px solid #cccccc;
    border-radius: 4px;
    margin-top: 12px;
    padding-top: 12px;
    font-weight: bold;
    color: #333333;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0px 3px 0px 3px;
}

QScrollArea {
    border: 1px solid #cccccc;
    border-radius: 4px;
    background-color: #ffffff;
}

QLabel#statusLabel {
    color: #666666;
    font-size: 9pt;
}

QLabel#titleLabel {
    font-size: 16pt;
    font-weight: bold;
    color: #333333;
}
"""

def apply_stylesheet(app):
    """Apply stylesheet to application"""
    app.setStyleSheet(STYLESHEET)