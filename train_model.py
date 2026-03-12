import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer


# ===========================
# 1️⃣ Load Dataset
# ===========================

# Load phishing URLs from the cleaned dataset
phishing_data = pd.read_csv("data/clean_phishing.csv")
phishing_data["label"] = 1  # Convert "bad" to binary 1

# Load benign URLs from the existing balanced dataset
benign_data = pd.read_csv("data/clean_balanced_phishing.csv")
benign_data = benign_data[benign_data["label"] == "good"]
benign_data["label"] = 0  # Convert to binary

# Combine both datasets
data = pd.concat([
    phishing_data[["url", "label"]],
    benign_data[["url", "label"]]
], ignore_index=True)

# Clean the data - remove corrupted URLs
def is_clean_url(url):
    if pd.isna(url):
        return False
    # Check if URL has too many non-printable characters
    non_printable = sum(1 for c in str(url) if ord(c) < 32 or ord(c) > 126)
    return non_printable < len(str(url)) * 0.1  # Less than 10% non-printable

print(f"Original dataset shape: {data.shape}")
data = data[data['url'].apply(is_clean_url)]
print(f"After cleaning: {data.shape}")

# Remove the Type column mapping since we already set labels directly
data.dropna(inplace=True)

print("Dataset shape:", data.shape)
print("\nLabel Distribution:")
print(data["label"].value_counts())

# ===========================
# 2️⃣ TF-IDF Vectorization
# ===========================

vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(3,5),
    max_features=10000
)

X = vectorizer.fit_transform(data["url"])
y = data["label"].values

# ===========================
# 3️⃣ Train-Test Split
# ===========================

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ===========================
# 4️⃣ Train Model
# ===========================

model = LogisticRegression(
    max_iter=3000,
    class_weight='balanced',
    solver='liblinear'
)

model.fit(X_train, y_train)

# ===========================
# 5️⃣ Evaluate
# ===========================

y_pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, y_pred))

# ===========================
# 6️⃣ Save Model + Vectorizer
# ===========================

os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/phishing_model.pkl")
joblib.dump(vectorizer, "model/vectorizer.pkl")

print("\n✅ Model and vectorizer saved successfully!")
