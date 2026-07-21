# AI Image Upscaler 4X

A Windows desktop application for upscaling images to 4X resolution using Real-ESRGAN open-source model.

## Features

- **4X Image Upscaling**: Upscale images from 1080p to 4320p and beyond
- **GPU Acceleration**: NVIDIA GPU support for fast processing
- **Multiple Formats**: Support for PNG and JPG images
- **User-friendly UI**: Drag-and-drop interface
- **Local Processing**: All processing done locally

## Installation

1. Clone or download the project
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate`
4. Install: `pip install -r backend/requirements.txt`
5. Run: `python frontend/app.py`

## Usage

1. Click "Open Image" or drag-drop an image
2. Click "Upscale Image"
3. Wait for processing to complete
4. Click "Save Upscaled Image"

## Performance

- CPU: ~30-60 seconds per 1080p image
- GPU: ~3-5 seconds per 1080p image

## System Requirements

- Windows 10 or later
- Python 3.10+
- 4GB RAM minimum (8GB recommended)
- Optional: NVIDIA GPU

## License

MIT License