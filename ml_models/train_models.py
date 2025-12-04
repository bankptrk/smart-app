"""
Train and save ML models for the smart app
"""

import joblib
import numpy as np
from sklearn.datasets import load_iris, load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
import os

# Create models directory if it doesn't exist
models_dir = os.path.dirname(os.path.abspath(__file__))

# ============================================
# 1. IRIS FLOWER CLASSIFICATION MODEL
# ============================================
print("Training Iris Flower Classifier...")
iris = load_iris()
X_iris = iris.data
y_iris = iris.target

X_train_iris, X_test_iris, y_train_iris, y_test_iris = train_test_split(
    X_iris, y_iris, test_size=0.2, random_state=42
)

iris_model = RandomForestClassifier(n_estimators=100, random_state=42)
iris_model.fit(X_train_iris, y_train_iris)
iris_score = iris_model.score(X_test_iris, y_test_iris)
print(f"Iris Model Accuracy: {iris_score:.4f}")

joblib.dump(iris_model, os.path.join(models_dir, "iris_model.pkl"))
joblib.dump(iris.feature_names, os.path.join(models_dir, "iris_features.pkl"))
joblib.dump(iris.target_names, os.path.join(models_dir, "iris_classes.pkl"))

# ============================================
# 2. DIGIT RECOGNITION MODEL
# ============================================
print("Training Digit Recognition Model...")
digits = load_digits()
X_digits = digits.data
y_digits = digits.target

# Scale the data
scaler = StandardScaler()
X_digits_scaled = scaler.fit_transform(X_digits)

X_train_digits, X_test_digits, y_train_digits, y_test_digits = train_test_split(
    X_digits_scaled, y_digits, test_size=0.2, random_state=42
)

digit_model = RandomForestClassifier(n_estimators=100, random_state=42)
digit_model.fit(X_train_digits, y_train_digits)
digit_score = digit_model.score(X_test_digits, y_test_digits)
print(f"Digit Model Accuracy: {digit_score:.4f}")

joblib.dump(digit_model, os.path.join(models_dir, "digit_model.pkl"))
joblib.dump(scaler, os.path.join(models_dir, "digit_scaler.pkl"))

# ============================================
# 3. HOUSE PRICE PREDICTION MODEL (Synthetic)
# ============================================
print("Training House Price Prediction Model...")
# Synthetic house data: [size_sqft, bedrooms, bathrooms, age_years]
np.random.seed(42)
n_samples = 200
X_house = np.random.rand(n_samples, 4) * [5000, 6, 4, 50]
# Price = 100 * sqft + 50000 * bedrooms + 30000 * bathrooms - 1000 * age + noise
y_house = (
    X_house[:, 0] * 100
    + X_house[:, 1] * 50000
    + X_house[:, 2] * 30000
    - X_house[:, 3] * 1000
    + np.random.normal(0, 50000, n_samples)
)

X_train_house, X_test_house, y_train_house, y_test_house = train_test_split(
    X_house, y_house, test_size=0.2, random_state=42
)

house_model = LinearRegression()
house_model.fit(X_train_house, y_train_house)
house_score = house_model.score(X_test_house, y_test_house)
print(f"House Price Model R² Score: {house_score:.4f}")

joblib.dump(house_model, os.path.join(models_dir, "house_model.pkl"))

# ============================================
# 4. SIMPLE SENTIMENT ANALYSIS (Text Classification)
# ============================================
print("Training Sentiment Analysis Model...")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample training data
texts = [
    "This product is amazing and great",
    "Love this, very happy",
    "Best purchase ever",
    "Terrible quality, very bad",
    "Awful experience, hate it",
    "Worst thing I bought",
    "Good but could be better",
    "Not bad, okay product",
    "Fantastic, highly recommend",
    "Disappointing and useless",
]
labels = [1, 1, 1, 0, 0, 0, 1, 1, 1, 0]  # 1 = positive, 0 = negative

vectorizer = TfidfVectorizer(max_features=100, lowercase=True)
X_text = vectorizer.fit_transform(texts)

sentiment_model = MultinomialNB()
sentiment_model.fit(X_text, labels)
sentiment_score = sentiment_model.score(X_text, labels)
print(f"Sentiment Model Accuracy: {sentiment_score:.4f}")

joblib.dump(sentiment_model, os.path.join(models_dir, "sentiment_model.pkl"))
joblib.dump(vectorizer, os.path.join(models_dir, "sentiment_vectorizer.pkl"))

print("\n✓ All models trained and saved successfully!")
