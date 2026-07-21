"""
Main application window UI
"""

import logging
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "backend"))

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QProgressBar, QFileDialog, QGroupBox, QComboBox
)
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt, pyqtSignal

from workers import UpscaleWorker, LoadImageWorker
from ui.dialogs import show_error, show_info, show_success, AboutDialog

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Image Upscaler 4X")
        self.setGeometry(100, 100, 1000, 700)
        
        self.current_image = None
        self.current_image_path = None
        self.upscaled_image = None
        self.upscaler = None
        self.image_processor = None
        
        self.setup_ui()
        self.setup_menu()
    
    def setup_ui(self):
        """Setup main UI components"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout()
        
        left_panel = self._create_image_panel()
        main_layout.addWidget(left_panel, 1)
        
        right_panel = self._create_control_panel()
        main_layout.addWidget(right_panel, 1)
        
        central_widget.setLayout(main_layout)
    
    def _create_image_panel(self) -> QGroupBox:
        """Create image display panel"""
        group = QGroupBox("Image Preview")
        layout = QVBoxLayout()
        
        self.image_label = QLabel()
        self.image_label.setMinimumSize(400, 400)
        self.image_label.setStyleSheet(
            "border: 2px dashed #cccccc; background-color: #f9f9f9;"
        )
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setText("Drop image here or use 'Open Image' button")
        self.image_label.setAcceptDrops(True)
        
        layout.addWidget(self.image_label)
        group.setLayout(layout)
        return group
    
    def _create_control_panel(self) -> QGroupBox:
        """Create control panel"""
        group = QGroupBox("Controls")
        layout = QVBoxLayout()
        
        self.open_btn = QPushButton("Open Image")
        self.open_btn.clicked.connect(self.open_image)
        layout.addWidget(self.open_btn)
        
        self.info_label = QLabel("No image loaded")
        self.info_label.setStyleSheet("color: #666666; font-size: 9pt;")
        layout.addWidget(self.info_label)
        
        layout.addSpacing(20)
        
        factor_layout = QHBoxLayout()
        factor_layout.addWidget(QLabel("Upscale Factor:"))
        self.factor_combo = QComboBox()
        self.factor_combo.addItems(["2X", "3X", "4X"])
        self.factor_combo.setCurrentText("4X")
        factor_layout.addWidget(self.factor_combo)
        factor_layout.addStretch()
        layout.addLayout(factor_layout)
        
        layout.addSpacing(10)
        
        self.upscale_btn = QPushButton("Upscale Image")
        self.upscale_btn.clicked.connect(self.upscale_image)
        self.upscale_btn.setEnabled(False)
        layout.addWidget(self.upscale_btn)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #666666; font-size: 9pt;")
        layout.addWidget(self.status_label)
        
        layout.addSpacing(20)
        
        self.save_btn = QPushButton("Save Upscaled Image")
        self.save_btn.clicked.connect(self.save_image)
        self.save_btn.setEnabled(False)
        layout.addWidget(self.save_btn)
        
        layout.addStretch()
        
        bottom_layout = QHBoxLayout()
        about_btn = QPushButton("About")
        about_btn.clicked.connect(self.open_about)
        bottom_layout.addStretch()
        bottom_layout.addWidget(about_btn)
        layout.addLayout(bottom_layout)
        
        group.setLayout(layout)
        return group
    
    def setup_menu(self):
        """Setup application menu"""
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu("File")
        
        open_action = file_menu.addAction("Open Image")
        open_action.triggered.connect(self.open_image)
        
        save_action = file_menu.addAction("Save Image")
        save_action.triggered.connect(self.save_image)
        
        file_menu.addSeparator()
        
        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        
        help_menu = menubar.addMenu("Help")
        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self.open_about)
    
    def set_upscaler(self, upscaler):
        self.upscaler = upscaler
    
    def set_image_processor(self, image_processor):
        self.image_processor = image_processor
    
    def open_image(self):
        file_filter = "Image Files (*.png *.jpg *.jpeg);;All Files (*)"
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "", file_filter
        )
        
        if file_path:
            self.load_image(file_path)
    
    def load_image(self, image_path: str):
        if not self.image_processor:
            show_error(self, "Error", "Image processor not initialized")
            return
        
        self.load_worker = LoadImageWorker(self.image_processor, image_path)
        self.load_worker.finished.connect(self._on_image_loaded)
        self.load_worker.error.connect(self._on_load_error)
        self.load_worker.start()
        
        self.status_label.setText("Loading image...")
    
    def _on_image_loaded(self, image: np.ndarray, info: dict):
        self.current_image = image
        self.current_image_path = info.get('path', 'Unknown')
        
        self._display_image(image)
        
        if info:
            info_text = f"{info.get('filename', 'Unknown')}\n"
            info_text += f"Size: {info.get('width')}x{info.get('height')} px\n"
            info_text += f"File: {info.get('file_size_mb'):.2f} MB"
            self.info_label.setText(info_text)
        
        self.upscale_btn.setEnabled(True)
        self.status_label.setText("Ready to upscale")
    
    def _on_load_error(self, error: str):
        show_error(self, "Error Loading Image", error)
        self.status_label.setText("Error loading image")
    
    def _display_image(self, image: np.ndarray):
        try:
            height, width = image.shape[:2]
            bytes_per_line = 3 * width
            
            if image.dtype != np.uint8:
                image = (image * 255).astype(np.uint8)
            
            q_image = QImage(
                image.data, width, height, bytes_per_line, QImage.Format.Format_RGB888
            )
            
            pixmap = QPixmap.fromImage(q_image)
            scaled_pixmap = pixmap.scaledToWidth(
                self.image_label.width() - 10, Qt.TransformationMode.SmoothTransformation
            )
            
            self.image_label.setPixmap(scaled_pixmap)
        
        except Exception as e:
            logger.error(f"Error displaying image: {e}")
            show_error(self, "Error", f"Failed to display image: {e}")
    
    def upscale_image(self):
        if self.current_image is None:
            show_error(self, "Error", "No image loaded")
            return
        
        if not self.upscaler:
            show_error(self, "Error", "Upscaler not initialized")
            return
        
        self.open_btn.setEnabled(False)
        self.upscale_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        factor_text = self.factor_combo.currentText()
        factor = int(factor_text.replace('X', ''))
        
        self.upscale_worker = UpscaleWorker(self.upscaler, self.current_image, factor)
        self.upscale_worker.progress.connect(self._on_upscale_progress)
        self.upscale_worker.finished.connect(self._on_upscale_finished)
        self.upscale_worker.error.connect(self._on_upscale_error)
        self.upscale_worker.start()
    
    def _on_upscale_progress(self, message: str, progress: int):
        self.status_label.setText(message)
        self.progress_bar.setValue(progress)
    
    def _on_upscale_finished(self, upscaled_image: np.ndarray):
        self.upscaled_image = upscaled_image
        self.progress_bar.setVisible(False)
        self.save_btn.setEnabled(True)
        
        self._display_image(upscaled_image)
        
        self.open_btn.setEnabled(True)
        self.upscale_btn.setEnabled(True)
        
        self.status_label.setText("Upscaling complete!")
        show_success(self, "Success", "Image upscaled successfully!")
    
    def _on_upscale_error(self, error: str):
        self.progress_bar.setVisible(False)
        self.open_btn.setEnabled(True)
        self.upscale_btn.setEnabled(True)
        
        self.status_label.setText("Upscaling failed")
        show_error(self, "Error", f"Upscaling failed: {error}")
    
    def save_image(self):
        if self.upscaled_image is None:
            show_error(self, "Error", "No upscaled image to save")
            return
        
        file_filter = "PNG Image (*.png);;JPEG Image (*.jpg);;All Files (*)"
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Image", "upscaled.png", file_filter
        )
        
        if file_path:
            if self.image_processor.save_image(self.upscaled_image, file_path):
                show_success(self, "Success", f"Image saved to:\n{file_path}")
            else:
                show_error(self, "Error", "Failed to save image")
    
    def open_about(self):
        dialog = AboutDialog(self)
        dialog.exec()
    
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            event.ignore()
    
    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if urls:
            file_path = urls[0].toLocalFile()
            if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
                self.load_image(file_path)
            else:
                show_error(self, "Error", "Invalid image format")