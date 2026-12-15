"""Palm Vein Payment System - Flask Server (Pretend Money Prototype)."""
from contextlib import contextmanager
from datetime import datetime
import os
import sqlite3
import threading
import time
import cv2
from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
import numpy as np
from werkzeug.security import check_password_hash, generate_password_hash
# ==============================================================================
# CONFIGURATION SECTION - Change your settings here
# ==============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEVICE_KEY = "palm-demo-key-1234"       # Must match palm_vein.ino and fake_scanner.py
MATCH_THRESHOLD = 0.35                  # Median template-match score needed to approve payment
DATABASE_PATH = os.path.join(BASE_DIR, "palm_pay.db")
SECRET_KEY = "college-palm-vein-secret-key"
HOST = "0.0.0.0"
PORT = 5000
JOB_TIMEOUT_SECONDS = 60                # Scans automatically expire after 60 seconds
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
