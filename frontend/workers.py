"""
Worker threads for background image processing
"""

import logging
from PyQt6.QtCore import QThread, pyqtSignal
import numpy as np

logger = logging.getLogger(__name__)


class UpscaleWorker(QThread):
    """Worker thread for image upscaling"""
    
    progress = pyqtSignal(str, int)
    finished = pyqtSignal(np.ndarray)
    error = pyqtSignal(str)
    
    def __init__(self, upscaler, input_image, scale_factor=4):
        super().__init__()
        self.upscaler = upscaler
        self.input_image = input_image
        self.scale_factor = scale_factor
    
    def run(self):
        """Run upscaling in background thread"""
        try:
            self.upscaler.progress_callback = self._on_progress
            output_image = self.upscaler.upscale(self.input_image, self.scale_factor)
            
            if output_image is not None:
                self.progress.emit("Complete!", 100)
                self.finished.emit(output_image)
            else:
                self.error.emit("Upscaling failed")
        
        except Exception as e:
            logger.error(f"Error in upscale worker: {e}")
            self.error.emit(str(e))
    
    def _on_progress(self, message: str, progress: int):
        """Emit progress signal"""
        self.progress.emit(message, progress)


class LoadImageWorker(QThread):
    """Worker thread for loading images"""
    
    finished = pyqtSignal(np.ndarray, dict)
    error = pyqtSignal(str)
    
    def __init__(self, image_processor, image_path):
        super().__init__()
        self.image_processor = image_processor
        self.image_path = image_path
    
    def run(self):
        """Load image in background thread"""
        try:
            image = self.image_processor.load_image(self.image_path)
            
            if image is not None:
                info = self.image_processor.get_image_info(self.image_path)
                self.finished.emit(image, info or {})
            else:
                self.error.emit("Failed to load image")
        
        except Exception as e:
            logger.error(f"Error loading image: {e}")
            self.error.emit(str(e))