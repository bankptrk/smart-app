"""
Flask backend for Smart ML App
Provides API endpoints for ML model predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import os
from pathlib import Path

app = Flask(__name__)
CORS(app)

# Get the models directory
models_dir = Path(__file__).parent.parent / "ml_models"


# Load models
def load_models():
    models = {}
    try:
        models["iris_model"] = joblib.load(models_dir / "iris_model.pkl")
        models["iris_features"] = joblib.load(models_dir / "iris_features.pkl")
        models["iris_classes"] = joblib.load(models_dir / "iris_classes.pkl")

        models["digit_model"] = joblib.load(models_dir / "digit_model.pkl")
        models["digit_scaler"] = joblib.load(models_dir / "digit_scaler.pkl")

        models["house_model"] = joblib.load(models_dir / "house_model.pkl")

        models["sentiment_model"] = joblib.load(models_dir / "sentiment_model.pkl")
        models["sentiment_vectorizer"] = joblib.load(
            models_dir / "sentiment_vectorizer.pkl"
        )

        return models
    except Exception as e:
        print(f"Error loading models: {e}")
        return None


MODELS = load_models()


# ============================================
# HEALTH CHECK
# ============================================
@app.route("/health", methods=["GET"])
def health():
    """Check if API is running"""
    return jsonify(
        {
            "status": "ok",
            "message": "Smart ML App API is running",
            "models_loaded": MODELS is not None,
        }
    )


# ============================================
# IRIS FLOWER CLASSIFICATION
# ============================================
@app.route("/api/iris/predict", methods=["POST"])
def predict_iris():
    """
    Predict iris flower type
    Expected JSON: {
        "sepal_length": float,
        "sepal_width": float,
        "petal_length": float,
        "petal_width": float
    }
    """
    try:
        data = request.get_json()

        # Extract features
        features = np.array(
            [
                [
                    data.get("sepal_length"),
                    data.get("sepal_width"),
                    data.get("petal_length"),
                    data.get("petal_width"),
                ]
            ]
        )

        # Make prediction
        prediction = MODELS["iris_model"].predict(features)[0]
        probabilities = MODELS["iris_model"].predict_proba(features)[0]

        return jsonify(
            {
                "success": True,
                "prediction": MODELS["iris_classes"][prediction],
                "prediction_index": int(prediction),
                "probabilities": {
                    MODELS["iris_classes"][i]: float(prob)
                    for i, prob in enumerate(probabilities)
                },
                "confidence": float(max(probabilities)),
            }
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/iris/info", methods=["GET"])
def iris_info():
    """Get information about iris model"""
    return jsonify(
        {
            "name": "Iris Flower Classifier",
            "description": "Classifies iris flowers into three species",
            "features": list(MODELS["iris_features"]),
            "classes": list(MODELS["iris_classes"]),
            "model_type": "Random Forest Classifier",
        }
    )


# ============================================
# DIGIT RECOGNITION
# ============================================
@app.route("/api/digit/predict", methods=["POST"])
def predict_digit():
    """
    Predict handwritten digit
    Expected JSON: {
        "pixels": list of 64 pixel values (8x8 image flattened)
    }
    """
    try:
        data = request.get_json()
        pixels = np.array(data.get("pixels")).reshape(1, -1)

        # Scale the input
        pixels_scaled = MODELS["digit_scaler"].transform(pixels)

        # Make prediction
        prediction = MODELS["digit_model"].predict(pixels_scaled)[0]
        probabilities = MODELS["digit_model"].predict_proba(pixels_scaled)[0]

        return jsonify(
            {
                "success": True,
                "prediction": int(prediction),
                "probabilities": {
                    str(i): float(prob) for i, prob in enumerate(probabilities)
                },
                "confidence": float(max(probabilities)),
            }
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/digit/info", methods=["GET"])
def digit_info():
    """Get information about digit recognition model"""
    return jsonify(
        {
            "name": "Handwritten Digit Recognizer",
            "description": "Recognizes handwritten digits (0-9) from 8x8 pixel images",
            "input_size": 64,
            "classes": list(range(10)),
            "model_type": "Random Forest Classifier",
        }
    )


# ============================================
# HOUSE PRICE PREDICTION
# ============================================
@app.route("/api/house/predict", methods=["POST"])
def predict_house():
    """
    Predict house price
    Expected JSON: {
        "size_sqft": float,
        "bedrooms": int,
        "bathrooms": float,
        "age_years": int
    }
    """
    try:
        data = request.get_json()

        features = np.array(
            [
                [
                    data.get("size_sqft"),
                    data.get("bedrooms"),
                    data.get("bathrooms"),
                    data.get("age_years"),
                ]
            ]
        )

        prediction = MODELS["house_model"].predict(features)[0]

        return jsonify(
            {"success": True, "predicted_price": float(prediction), "currency": "USD"}
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/house/info", methods=["GET"])
def house_info():
    """Get information about house price model"""
    return jsonify(
        {
            "name": "House Price Predictor",
            "description": "Predicts house prices based on property features",
            "features": ["size_sqft", "bedrooms", "bathrooms", "age_years"],
            "model_type": "Linear Regression",
            "output": "Predicted price in USD",
        }
    )


# ============================================
# SENTIMENT ANALYSIS
# ============================================
@app.route("/api/sentiment/predict", methods=["POST"])
def predict_sentiment():
    """
    Predict sentiment of text
    Expected JSON: {
        "text": "Your text here"
    }
    """
    try:
        data = request.get_json()
        text = data.get("text", "")

        # Vectorize the text
        text_vector = MODELS["sentiment_vectorizer"].transform([text])

        # Make prediction
        prediction = MODELS["sentiment_model"].predict(text_vector)[0]
        probabilities = MODELS["sentiment_model"].predict_proba(text_vector)[0]

        sentiment_labels = ["Negative", "Positive"]

        return jsonify(
            {
                "success": True,
                "sentiment": sentiment_labels[prediction],
                "sentiment_index": int(prediction),
                "probabilities": {
                    "negative": float(probabilities[0]),
                    "positive": float(probabilities[1]),
                },
                "confidence": float(max(probabilities)),
            }
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/sentiment/info", methods=["GET"])
def sentiment_info():
    """Get information about sentiment model"""
    return jsonify(
        {
            "name": "Sentiment Analyzer",
            "description": "Analyzes sentiment of text (positive/negative)",
            "classes": ["Negative", "Positive"],
            "model_type": "Naive Bayes with TF-IDF",
        }
    )


# ============================================
# DASHBOARD / ALL MODELS
# ============================================
@app.route("/api/models", methods=["GET"])
def list_models():
    """Get list of all available models"""
    return jsonify(
        {
            "models": [
                {
                    "name": "Iris Flower Classifier",
                    "endpoint": "/api/iris/predict",
                    "info_endpoint": "/api/iris/info",
                },
                {
                    "name": "Digit Recognizer",
                    "endpoint": "/api/digit/predict",
                    "info_endpoint": "/api/digit/info",
                },
                {
                    "name": "House Price Predictor",
                    "endpoint": "/api/house/predict",
                    "info_endpoint": "/api/house/info",
                },
                {
                    "name": "Sentiment Analyzer",
                    "endpoint": "/api/sentiment/predict",
                    "info_endpoint": "/api/sentiment/info",
                },
            ]
        }
    )


# ============================================
# ERROR HANDLERS
# ============================================
@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"success": False, "error": "Internal server error"}), 500


if __name__ == "__main__":
    if MODELS is None:
        print("Error: Models failed to load. Please run train_models.py first")
        exit(1)
    app.run(debug=True, host="0.0.0.0", port=5000)
