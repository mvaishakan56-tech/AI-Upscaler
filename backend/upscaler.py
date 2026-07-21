"""
Image upscaling using OpenCV (simple, no build issues)
"""

import logging
from typing import Optional, Callable
import numpy as np
import cv2

logger = logging.getLogger(__name__)


class ImageUpscaler:
    """Handle image upscaling with OpenCV"""
    
    def __init__(self, progress_callback: Optional[Callable] = None):
        """Initialize upscaler"""
        self.progress_callback = progress_callback
        self.model_loaded = True  # OpenCV doesn't need model loading
        logger.info("Upscaler initialized (OpenCV mode)")
    
    def load_model(self) -> bool:
        """Load model (not needed for OpenCV)"""
        logger.info("OpenCV upscaling ready")
        self._emit_progress("Ready for upscaling", 100)
        return True
    
    def upscale(self, input_image: np.ndarray, scale_factor: int = 4) -> Optional[np.ndarray]:
        """
        Upscale image using OpenCV
        
        Args:
            input_image: Input image as numpy array (RGB)
            scale_factor: Upscaling factor (2, 3, or 4)
            
        Returns:
            Upscaled image as numpy array
        """
        try:
            if input_image is None:
                logger.error("Input image is None")
                return None
            
            logger.info(f"Upscaling image: {input_image.shape} with {scale_factor}X factor")
            self._emit_progress("Processing image...", 25)
            
            # Ensure image is in correct format
            if input_image.dtype != np.uint8:
                input_image = (input_image * 255).astype(np.uint8)
            
            # Convert RGB to BGR for OpenCV
            bgr_image = cv2.cvtColor(input_image, cv2.COLOR_RGB2BGR)
            
            self._emit_progress("Upscaling...", 50)
            
            # Calculate output size
            height, width = bgr_image.shape[:2]
            new_width = width * scale_factor
            new_height = height * scale_factor
            
            # Use INTER_CUBIC for better quality (slower but better)
            output_bgr = cv2.resize(
                bgr_image,
                (new_width, new_height),
                interpolation=cv2.INTER_CUBIC
            )
            
            self._emit_progress("Post-processing...", 85)
            
            # Apply slight sharpening to improve quality
            kernel = np.array([[-1, -1, -1],
                              [-1,  9, -1],
                              [-1, -1, -1]]) / 1.0
            
            output_bgr = cv2.filter2D(output_bgr, -1, kernel)
            
            # Convert BGR back to RGB
            output_image = cv2.cvtColor(output_bgr, cv2.COLOR_BGR2RGB)
            
            self._emit_progress("Complete!", 100)
            logger.info(f"Upscaled image: {output_image.shape}")
            
            return output_image
        
        except Exception as e:
            logger.error(f"Error during upscaling: {e}")
            self._emit_progress(f"Error: {e}", 0)
            return None
    
    def _emit_progress(self, message: str, progress: int) -> None:
        """Emit progress update"""
        if self.progress_callback:
            try:
                self.progress_callback(message, progress)
            except Exception as e:
                logger.error(f"Error in progress callback: {e}")
    
    def unload_model(self) -> None:
        """Unload model (no-op for OpenCV)"""
        logger.info("Upscaler unloaded")