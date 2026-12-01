"""PhishGuard Flask web app. Run train.py first, then: python app.py"""
import os

import joblib
from flask import Flask, jsonify, render_template, request

from features import extract_features

app = Flask(__name__)
MODEL_PATH = "model.joblib"
model = joblib.load(MODEL_PATH) if os.path.exists(MODEL_PATH) else None


def check_url(url: str) -> dict:
    proba = float(model.predict_proba([extract_features(url)])[0][1])
    return {"url": url, "phishing_probability": round(proba, 3),
            "verdict": "PHISHING" if proba >= 0.5 else "SAFE"}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not found. Run train.py first."}), 500
    url = (request.get_json(silent=True) or {}).get("url", "").strip()
    if not url:
        return jsonify({"error": "Please enter a URL."}), 400
    return jsonify(check_url(url))


if __name__ == "__main__":
    app.run(debug=True)
