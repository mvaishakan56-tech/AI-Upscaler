"""
PyQt6 Desktop Application Entry Point
"""

import sys
import logging
from pathlib import Path

# Add backend to path FIRST
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import PyQt6 BEFORE anything else
from PyQt6.QtWidgets import QApplication, QMessageBox


def main():
    """Main application entry point"""
    try:
        # Create QApplication - MUST be first
        logger.info("Creating QApplication...")
        app = QApplication(sys.argv)
        
        # Set application info
        app.setApplicationName("AI Image Upscaler 4X")
        app.setApplicationVersion("1.0.0")
        logger.info("QApplication created")
        
        # Now import backend
        logger.info("Importing backend modules...")
        from upscaler import ImageUpscaler
        from image_processor import ImageProcessor
        logger.info("Backend modules imported")
        
        # Now import UI
        logger.info("Importing UI modules...")
        from ui.main_window import MainWindow
        from ui.styles import apply_stylesheet
        logger.info("UI modules imported")
        
        # Apply stylesheet
        logger.info("Applying stylesheet...")
        apply_stylesheet(app)
        
        # Create main window
        logger.info("Creating main window...")
        window = MainWindow()
        
        # Initialize backend
        logger.info("Initializing image processor...")
        image_processor = ImageProcessor()
        window.set_image_processor(image_processor)
        
        logger.info("Initializing upscaler...")
        upscaler = ImageUpscaler()
        window.set_upscaler(upscaler)
        
        # Show window
        logger.info("Showing main window...")
        window.show()
        
        logger.info("✓ Application started successfully!")
        
        # Run the application
        sys.exit(app.exec())
    
    except ImportError as e:
        logger.error(f"Import error: {e}", exc_info=True)
        try:
            app = QApplication.instance()
            if app is None:
                app = QApplication(sys.argv)
            QMessageBox.critical(None, "Import Error", f"Failed to import module:\n{str(e)}")
        except:
            print(f"Import Error: {e}")
        sys.exit(1)
    
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        try:
            app = QApplication.instance()
            if app is None:
                app = QApplication(sys.argv)
            QMessageBox.critical(None, "Error", f"Failed to start application:\n{str(e)}")
        except:
            print(f"Fatal Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()