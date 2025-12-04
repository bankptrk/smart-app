# 🤖 Smart ML App - Interactive Machine Learning Demo

A full-stack web application demonstrating **basic AI/ML concepts** with interactive examples. Perfect for learning machine learning fundamentals!

## 🎯 Features

### 1. **🌸 Iris Flower Classifier**
- Classify iris flowers into 3 species (Setosa, Versicolor, Virginica)
- Input: Sepal/Petal measurements (cm)
- Model: Random Forest Classifier
- Shows confidence scores for each species

### 2. **🔢 Digit Recognition**
- Draw a handwritten digit (0-9) and let AI recognize it
- Interactive canvas drawing board
- Model: Random Forest with 8x8 image input
- Real-time classification with confidence

### 3. **🏠 House Price Predictor**
- Estimate house prices based on features
- Input: Size, bedrooms, bathrooms, age
- Model: Linear Regression
- Quick price estimation

### 4. **💬 Sentiment Analysis**
- Analyze sentiment of any text (positive/negative)
- Uses TF-IDF vectorization + Naive Bayes
- Shows confidence scores for both sentiments

## 🛠️ Tech Stack

**Backend:**
- Flask - Web framework
- Scikit-Learn - ML algorithms
- Pandas, NumPy - Data processing
- Joblib - Model serialization

**Frontend:**
- HTML5 - Canvas for drawing
- CSS3 - Modern styling with gradients
- Vanilla JavaScript - No framework dependencies

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Quick Start

### Step 1: Clone/Navigate to Project
```bash
cd /Users/pattarakornkitivorapanya/Repositories/ML/smart-app
```

### Step 2: Set Up Backend

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
```

### Step 3: Train ML Models

```bash
# Train and save all models
python ml_models/train_models.py
```

You should see output like:
```
Training Iris Flower Classifier...
Iris Model Accuracy: 1.0000
Training Digit Recognition Model...
Digit Model Accuracy: 0.9667
Training House Price Prediction Model...
House Price Model R² Score: 0.9999
Training Sentiment Analysis Model...
Sentiment Model Accuracy: 1.0000

✓ All models trained and saved successfully!
```

### Step 4: Start Backend Server

```bash
# From the smart-app directory
python backend/app.py
```

The API will be available at `http://localhost:5000`

### Step 5: Open Frontend

Open `frontend/index.html` in your web browser, or use a simple HTTP server:

```bash
# Option 1: Open directly
open frontend/index.html

# Option 2: Use Python's HTTP server
cd frontend
python3 -m http.server 8000
# Then visit http://localhost:8000
```

## 📚 API Documentation

### Health Check
```
GET /health
```
Returns API status and model loading status.

### Iris Flower Classification
```
POST /api/iris/predict
Content-Type: application/json

{
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}

Response:
{
    "success": true,
    "prediction": "setosa",
    "prediction_index": 0,
    "probabilities": {
        "setosa": 0.99,
        "versicolor": 0.01,
        "virginica": 0.00
    },
    "confidence": 0.99
}
```

### Digit Recognition
```
POST /api/digit/predict
Content-Type: application/json

{
    "pixels": [list of 64 normalized pixel values (0-16)]
}

Response:
{
    "success": true,
    "prediction": 7,
    "probabilities": {
        "0": 0.01,
        "1": 0.02,
        ...
        "7": 0.95,
        ...
        "9": 0.01
    },
    "confidence": 0.95
}
```

### House Price Prediction
```
POST /api/house/predict
Content-Type: application/json

{
    "size_sqft": 2000,
    "bedrooms": 3,
    "bathrooms": 2,
    "age_years": 10
}

Response:
{
    "success": true,
    "predicted_price": 450000.00,
    "currency": "USD"
}
```

### Sentiment Analysis
```
POST /api/sentiment/predict
Content-Type: application/json

{
    "text": "This product is amazing!"
}

Response:
{
    "success": true,
    "sentiment": "Positive",
    "sentiment_index": 1,
    "probabilities": {
        "negative": 0.05,
        "positive": 0.95
    },
    "confidence": 0.95
}
```

### Get Model Information
```
GET /api/iris/info
GET /api/digit/info
GET /api/house/info
GET /api/sentiment/info
GET /api/models
```

## 📁 Project Structure

```
smart-app/
├── backend/
│   ├── app.py                 # Flask API server
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── index.html             # Main web interface
│   ├── styles.css             # Styling
│   └── script.js              # Frontend logic
├── ml_models/
│   ├── train_models.py        # Model training script
│   ├── iris_model.pkl         # Trained Iris classifier
│   ├── digit_model.pkl        # Trained Digit recognizer
│   ├── digit_scaler.pkl       # Digit data scaler
│   ├── house_model.pkl        # Trained House price model
│   ├── sentiment_model.pkl    # Trained Sentiment classifier
│   └── sentiment_vectorizer.pkl # Text vectorizer
└── README.md                  # This file
```

## 🎓 Learning Concepts

This app demonstrates:

1. **Supervised Learning**
   - Classification (Iris, Digits, Sentiment)
   - Regression (House Prices)

2. **Popular Algorithms**
   - Random Forest (Iris, Digits)
   - Linear Regression (House Prices)
   - Naive Bayes (Sentiment)

3. **Feature Engineering**
   - Measurements (Iris)
   - Images/Pixels (Digits)
   - Text vectorization (Sentiment)

4. **Model Evaluation**
   - Accuracy scores
   - Probability distributions
   - Confidence metrics

5. **Web Integration**
   - REST API design
   - Model serialization
   - Real-time predictions

## 🔧 Customization

### Add Your Own Data

Edit `ml_models/train_models.py` to:
- Load different datasets
- Train different models
- Adjust hyperparameters
- Add new models

### Customize Frontend

Edit `frontend/index.html` to:
- Change colors and styling
- Add new model sections
- Modify input fields

### Extend API

Edit `backend/app.py` to:
- Add new endpoints
- Integrate new models
- Add authentication
- Enable data logging

## 🐛 Troubleshooting

### "Models failed to load"
```bash
# Re-train models
python ml_models/train_models.py
```

### "Connection refused" error
```bash
# Make sure backend is running
python backend/app.py
# Check that it's running on http://localhost:5000
```

### Canvas not drawing
- Check that JavaScript is enabled
- Try a different browser
- Clear browser cache

### CORS errors
- Backend already has CORS enabled
- Check that both frontend and backend are running

## 📈 Model Performance

After training, expected accuracy/scores:

| Model | Accuracy/Score |
|-------|-----------------|
| Iris Classifier | ~100% |
| Digit Recognition | ~96-97% |
| House Price Prediction | ~99%+ R² |
| Sentiment Analysis | ~90%+ |

## 🌟 Next Steps for Learning

1. **Modify Training Data**
   - Try different iris samples
   - Generate different house features

2. **Improve Models**
   - Try different algorithms
   - Tune hyperparameters
   - Add more training data

3. **Add New Features**
   - Support for image upload (digits)
   - Batch predictions
   - Model retraining UI

4. **Explore Deep Learning**
   - Replace Random Forest with Neural Networks
   - Use TensorFlow/PyTorch
   - Try transfer learning

## 📚 Resources for Learning

- [Scikit-Learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [ML Basics](https://developers.google.com/machine-learning/crash-course)
- [Kaggle Datasets](https://www.kaggle.com/datasets)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to:
- Report issues
- Suggest improvements
- Add new models
- Improve documentation

---

**Happy Learning! 🚀**

Built with ❤️ for ML enthusiasts and students
