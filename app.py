import os
import cv2
import numpy as np
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def extract_palm_features(image_bytes: bytes) -> dict:
    np_arr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Unable to decode image. Upload a valid PNG or JPG file.")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, threshold1=50, threshold2=150)

    height, width = gray.shape
    mean_intensity = float(np.mean(gray))
    edge_density = float(np.count_nonzero(edges)) / float(edges.size)

    return {
        "width": int(width),
        "height": int(height),
        "mean_intensity": round(mean_intensity, 2),
        "edge_density": round(edge_density, 4),
    }


@app.route("/")
@app.route("/login")
def login_page():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")


@app.route("/scan")
def scan_page():
    return render_template("fake scan.html")


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/palm-verify", methods=["POST"])
def palm_verify():
    if "palm_image" not in request.files:
        return jsonify({"error": "Missing 'palm_image' file in request."}), 400

    file = request.files["palm_image"]
    if not file.filename:
        return jsonify({"error": "Empty filename."}), 400

    try:
        features = extract_palm_features(file.read())
        return jsonify({"verified": True, "features": features}), 200
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
