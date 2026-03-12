
import os
print("Loading model from:", os.path.abspath("model/phishing_model.pkl"))
print("Loading vectorizer from:", os.path.abspath("model/vectorizer.pkl"))
import joblib

# ==========================
# Load Model & Vectorizer
# ==========================

model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

print("======================================")
print("Model Classes:", model.classes_)
print("======================================")

print("\nClass Meaning:")
print("1 =", "Phishing")
print("0 =", "Legitimate")
print("======================================")

# ==========================
# Test URLs
# ==========================

test_urls = [
    "https://www.google.com",
    "https://github.com",
    "http://secure-login-bank-update.com",
    "http://paypal-login-verify.com",
    "http://example.com"
]

for url in test_urls:
    X = vectorizer.transform([url])
    
    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    print("\n--------------------------------------")
    print("URL:", url)
    print("Prediction:", prediction)
    print("Probabilities:", probabilities)
    
    if prediction == 1:
        print("Interpretation: Phishing ❌")
    else:
        print("Interpretation: Legitimate ✅")

print("\n======================================")
print("Debug Completed")
print("======================================")