""
Fake ESP32-CAM Scanner for testing without hardware.
Polls GET /device/job and uploads 76800-byte (320x240) greyscale palm vein frames
to POST /device/image?job=<id> just like the real ESP32-CAM.
Examples:
  python tools/fake_scanner.py                 # Normal matching palm (for register & pay)
  python tools/fake_scanner.py --mode stranger # Different palm (tests "Not matched")
  python tools/fake_scanner.py --mode dark     # Too dark frame (tests rejection)
  python tools/fake_scanner.py --mode bright   # Washed-out frame (tests rejection)
"""
import argparse
import time
import urllib.error
import urllib.request
import cv2
import numpy as np
WIDTH = 320
HEIGHT = 240
def generate_palm_vein_frame(mode="match", shift_x=0, shift_y=0, noise_seed=None):
    """Create a synthetic 320x240 8-bit greyscale image with realistic dark palm veins."""
    if mode == "dark":
        rng = np.random.default_rng(noise_seed)
        return np.clip(rng.normal(15, 3, (HEIGHT, WIDTH)), 0, 255).astype(np.uint8)
    if mode == "bright":
        rng = np.random.default_rng(noise_seed)
