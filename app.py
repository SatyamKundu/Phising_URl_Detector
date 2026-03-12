from flask import Flask, render_template, request, jsonify
import joblib
import os
from urllib.parse import urlparse

app = Flask(__name__)

# ==========================
# Load Model & Vectorizer
# ==========================

MODEL_PATH = "model/phishing_model.pkl"
VECTORIZER_PATH = "model/vectorizer.pkl"

if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
    raise FileNotFoundError("Model or vectorizer file not found. Train the model first.")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)

print("✅ Model loaded successfully")
print("Model classes:", model.classes_)


# ==========================
# Helper Function
# ==========================

def predict_url(url):
    features = vectorizer.transform([url])
    
    prediction = model.predict(features)[0]
    
    # SAFE probability extraction
    probs = model.predict_proba(features)[0]
    phishing_index = list(model.classes_).index(1)
    probability = probs[phishing_index]
    return prediction, probability


# ==========================
# Home Route
# ==========================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Form Prediction Route
# ==========================

@app.route("/predict", methods=["POST"])
def predict():
    url = request.form.get("url")

    if not url:
        return render_template("index.html", result="Invalid URL", color="red")

    prediction, probability = predict_url(url)

    if prediction == 1:
        result = "Phishing URL ❌"
        color = "red"
    else:
        result = "Legitimate URL ✅"
        color = "green"

    return render_template(
        "index.html",
        result=result,
        probability=round(probability * 100, 2),
        color=color
    )


# ==========================
# API Route (JSON)
# ==========================

@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"]

    prediction, probability = predict_url(url)

    return jsonify({
        "url": url,
        "prediction": int(prediction),
        "phishing_probability": round(probability * 100, 2)
    })


# ==========================
# Run App
# ==========================

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)