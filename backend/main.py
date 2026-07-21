"""
Backend entry point for testing upscaling without GUI
"""

import logging
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_backend():
    """Setup and test backend components"""
    try:
        logger.info("Starting backend setup...")
        
        from config import DEVICE, UPSCALE_FACTOR
        from upscaler import ImageUpscaler
        from image_processor import ImageProcessor
        
        logger.info(f"Device: CPU (OpenCV mode - no CUDA needed)")
        logger.info(f"Upscale Factor: {UPSCALE_FACTOR}X")
        
        logger.info("Initializing upscaler...")
        upscaler = ImageUpscaler()
        
        logger.info("Loading upscaler...")
        if upscaler.load_model():
            logger.info("✓ Upscaler loaded successfully!")
        else:
            logger.error("✗ Failed to load upscaler")
            return False
        
        logger.info("✓ Backend setup complete!")
        logger.info("Run 'python frontend/app.py' to start the GUI application")
        
        return True
    
    except Exception as e:
        logger.error(f"Error during backend setup: {e}", exc_info=True)
        return False


if __name__ == "__main__":
    success = setup_backend()
    sys.exit(0 if success else 1)