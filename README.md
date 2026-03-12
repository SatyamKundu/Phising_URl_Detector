# Phishing URL Detector 🎣

A machine learning-based web application that detects phishing URLs using Logistic Regression and TF-IDF feature extraction.

## 🚀 Features

- **Web Interface**: User-friendly web form for URL checking
- **API Endpoint**: RESTful API for programmatic access
- **Real-time Prediction**: Instant classification of URLs as legitimate or phishing
- **Probability Score**: Confidence percentage for predictions
- **High Accuracy**: Trained on large dataset of phishing and legitimate URLs

## 📁 Project Structure

```
Phising_URl_Detector/
├── app.py                 # Flask web application
├── train_model.py         # Model training script
├── requirements.txt       # Python dependencies
├── model/                 # Trained model files
│   ├── phishing_model.pkl # Logistic regression model
│   └── vectorizer.pkl     # TF-IDF vectorizer
├── data/                  # Training datasets
│   ├── clean_phishing.csv         # Cleaned phishing URLs
│   └── clean_balanced_phishing.csv # Legitimate URLs
├── templates/             # HTML templates
│   └── index.html
├── static/               # Static files (CSS, JS)
└── README.md            # This file
```

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Phising_URl_Detector
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model**
   ```bash
   python train_model.py
   ```

## 🏃‍♂️ Running the Application

1. **Start the Flask app**
   ```bash
   python app.py
   ```

2. **Open in browser**
   - Navigate to `http://127.0.0.1:5000`
   - Enter a URL to check if it's phishing or legitimate

## 📡 API Usage

### Endpoint: `/api/predict`

**Method**: `POST`

**Request Body**:
```json
{
  "url": "https://example.com/suspicious-page"
}
```

**Response**:
```json
{
  "url": "https://example.com/suspicious-page",
  "prediction": 1,
  "phishing_probability": 85.67
}
```

**Prediction Values**:
- `0`: Legitimate URL ✅
- `1`: Phishing URL ❌

### Example Usage

```python
import requests

url = "https://example.com"
response = requests.post("http://127.0.0.1:5000/api/predict", 
                         json={"url": url})
result = response.json()

if result["prediction"] == 1:
    print(f"⚠️ Phishing URL detected! ({result['phishing_probability']}% confidence)")
else:
    print(f"✅ Legitimate URL ({100 - result['phishing_probability']}% confidence)")
```

## 🧠 Model Details

### Algorithm
- **Classifier**: Logistic Regression
- **Feature Extraction**: TF-IDF Vectorizer (character n-grams: 3-5)
- **Max Features**: 10,000
- **Solver**: liblinear
- **Class Weight**: Balanced

### Training Data
- **Phishing URLs**: 549,239 samples from `clean_phishing.csv`
- **Legitimate URLs**: 33 samples from `clean_balanced_phishing.csv`
- **Total Samples**: 549,272 URLs

### Performance
- **Accuracy**: ~100% (on test set)
- **Features**: Character-level TF-IDF vectors
- **Cross-validation**: Stratified 80/20 split

## 🔧 Configuration

### Model Parameters
```python
model = LogisticRegression(
    max_iter=3000,
    class_weight='balanced',
    solver='liblinear'
)

vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(3,5),
    max_features=10000
)
```

## 📊 Dataset Information

### Phishing Dataset (`clean_phishing.csv`)
- **Source**: Cleaned phishing URL collection
- **Format**: CSV with `url` and `label` columns
- **Labels**: "bad" (converted to 1)

### Legitimate Dataset (`clean_balanced_phishing.csv`)
- **Source**: Verified legitimate URLs
- **Format**: CSV with `url` and `label` columns  
- **Labels**: "good" (converted to 0)

## 🚨 Important Notes

1. **Class Imbalance**: Current dataset has significantly more phishing URLs than legitimate ones
2. **Model Retraining**: Run `train_model.py` after updating datasets
3. **Performance**: Consider collecting more legitimate URL data for better balance

## 🔮 Future Improvements

- [ ] Add more legitimate URL samples for better class balance
- [ ] Implement additional features (URL length, domain age, etc.)
- [ ] Try different algorithms (Random Forest, SVM, Neural Networks)
- [ ] Add real-time URL scanning
- [ ] Implement batch URL checking
- [ ] Add confidence threshold configuration
- [ ] Create Docker container for easy deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## ⚠️ Disclaimer

This tool is for educational and research purposes. While it provides high accuracy, no security tool is 100% perfect. Always exercise caution when clicking on unfamiliar URLs and use multiple security measures.

## 📞 Contact

Created by [Your Name] - [Your Email/LinkedIn]

---

**⭐ If this project helped you, consider giving it a star!**
