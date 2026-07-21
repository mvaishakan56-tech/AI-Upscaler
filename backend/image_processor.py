"""
Image processing utilities for loading, saving, and validating images
"""

import os
from pathlib import Path
from PIL import Image
import numpy as np
from typing import Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class ImageProcessor:
    """Handle image I/O operations"""
    
    SUPPORTED_FORMATS = ('png', 'jpg', 'jpeg')
    MAX_IMAGE_SIZE = (16000, 16000)  # Maximum dimensions
    
    @staticmethod
    def validate_image(image_path: str) -> bool:
        """Validate if image file exists and is supported format"""
        try:
            if not os.path.exists(image_path):
                logger.error(f"Image file not found: {image_path}")
                return False
            
            ext = Path(image_path).suffix.lower().lstrip('.')
            if ext not in ImageProcessor.SUPPORTED_FORMATS:
                logger.error(f"Unsupported format: {ext}")
                return False
            
            with Image.open(image_path) as img:
                if img.size[0] > ImageProcessor.MAX_IMAGE_SIZE[0] or \
                   img.size[1] > ImageProcessor.MAX_IMAGE_SIZE[1]:
                    logger.error(f"Image dimensions exceed maximum: {img.size}")
                    return False
            
            return True
        except Exception as e:
            logger.error(f"Error validating image: {e}")
            return False
    
    @staticmethod
    def load_image(image_path: str) -> Optional[np.ndarray]:
        """Load image as numpy array"""
        try:
            if not ImageProcessor.validate_image(image_path):
                return None
            
            img = Image.open(image_path)
            
            if img.mode != 'RGB':
                if img.mode == 'RGBA':
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[3])
                    img = background
                else:
                    img = img.convert('RGB')
            
            img_array = np.array(img)
            logger.info(f"Image loaded: {image_path}, Size: {img.size}")
            return img_array
        
        except Exception as e:
            logger.error(f"Error loading image: {e}")
            return None
    
    @staticmethod
    def save_image(img_array: np.ndarray, output_path: str, 
                   quality: int = 95) -> bool:
        """Save numpy array as image file"""
        try:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            img = Image.fromarray(img_array.astype('uint8'))
            ext = Path(output_path).suffix.lower()
            
            if ext in ['.jpg', '.jpeg']:
                img.save(output_path, 'JPEG', quality=quality)
            else:
                img.save(output_path, 'PNG')
            
            logger.info(f"Image saved: {output_path}, Size: {img.size}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving image: {e}")
            return False
    
    @staticmethod
    def get_image_info(image_path: str) -> Optional[dict]:
        """Get image information"""
        try:
            if not ImageProcessor.validate_image(image_path):
                return None
            
            img = Image.open(image_path)
            info = {
                'path': image_path,
                'filename': os.path.basename(image_path),
                'size': img.size,
                'width': img.size[0],
                'height': img.size[1],
                'format': img.format,
                'mode': img.mode,
                'file_size_mb': os.path.getsize(image_path) / (1024 * 1024)
            }
            return info
        
        except Exception as e:
            logger.error(f"Error getting image info: {e}")
            return None
    
    @staticmethod
    def calculate_upscaled_size(original_size: Tuple[int, int], 
                               scale_factor: int) -> Tuple[int, int]:
        """Calculate upscaled image dimensions"""
        return (original_size[0] * scale_factor, original_size[1] * scale_factor)