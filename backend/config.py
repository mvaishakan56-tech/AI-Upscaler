# config.py — Save this in C:\AI-Upscaler\backend\config.py

import torch

# ── Device Settings ────────────────────────────────────────────
# Auto-detect GPU, fallback to CPU
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# ── Upscale Settings ───────────────────────────────────────────
UPSCALE_FACTOR = 4          # 2, 4, or 8
MODE = "photo"              # "photo", "anime", "general"

# ── Model Settings ─────────────────────────────────────────────
MODEL_NAME = f"RealESRGAN_x{UPSCALE_FACTOR}plus"
MODEL_CACHE_DIR = "models"  # folder to save downloaded models

# ── Output Settings ────────────────────────────────────────────
OUTPUT_FORMAT = "PNG"       # PNG or JPEG
OUTPUT_QUALITY = 95         # 1-100 (for JPEG only)
OUTPUT_FOLDER = "output"    # folder to save upscaled images

# ── Processing Settings ────────────────────────────────────────
TILE_SIZE = 512             # reduce if you get out-of-memory error
TILE_PAD = 10
NUM_THREADS = 4             # parallel processing threads

print(f"✅ Config loaded — Device: {DEVICE}, Scale: {UPSCALE_FACTOR}x")