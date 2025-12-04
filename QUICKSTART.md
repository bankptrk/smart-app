# 🚀 Quick Start Guide

Get the Smart ML App running in 5 minutes!

## Option 1: Automated Setup (Easiest)

```bash
# Navigate to project directory
cd /Users/pattarakornkitivorapanya/Repositories/ML/smart-app

# Run setup script
chmod +x setup.sh
./setup.sh

# Start backend server
python backend/app.py

# In another terminal, open frontend
open frontend/index.html
```

## Option 2: Manual Setup

### Step 1: Create Virtual Environment
```bash
cd /Users/pattarakornkitivorapanya/Repositories/ML/smart-app
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### Step 3: Train Models
```bash
python ml_models/train_models.py
```

### Step 4: Start Backend
```bash
python backend/app.py
```

You'll see:
```
 * Running on http://localhost:5000
 * Debug mode: on
```

### Step 5: Open Frontend

In a new terminal:
```bash
cd frontend
python3 -m http.server 8000
```

Then open your browser to: `http://localhost:8000`

Or simply open the HTML file:
```bash
open frontend/index.html
```

## 🎯 Testing the Models

### Try the Iris Classifier
1. Keep default values or enter custom flower measurements
2. Click "Predict Species"
3. See the prediction with confidence scores

### Try Digit Recognition
1. Draw a digit (0-9) on the canvas
2. Click "Recognize Digit"
3. See the prediction and confidence for each digit

### Try House Price Predictor
1. Enter house details (size, bedrooms, etc.)
2. Click "Estimate Price"
3. Get instant price estimation

### Try Sentiment Analysis
1. Enter any text
2. Click "Analyze Sentiment"
3. See if it's positive or negative with confidence

## ✅ Verification

### Check API is working
```bash
curl http://localhost:5000/health
```

Expected response:
```json
{
  "status": "ok",
  "message": "Smart ML App API is running",
  "models_loaded": true
}
```

## 🔧 Common Issues

**"No module named 'flask'"**
```bash
source venv/bin/activate
pip install -r backend/requirements.txt
```

**"Port 5000 already in use"**
```bash
# Use a different port
python backend/app.py --port 5001
# Then update API_BASE_URL in frontend/script.js
```

**"Models not found"**
```bash
python ml_models/train_models.py
```

**Frontend shows "Connection refused"**
- Make sure backend is running: `python backend/app.py`
- Check it's on http://localhost:5000

## 📚 What to Explore Next

1. **Modify inputs** - Try different values for each model
2. **Check accuracy** - Look at the accuracy scores
3. **Understand the models** - Read the comments in `train_models.py`
4. **Experiment** - Change hyperparameters and retrain
5. **Add features** - Extend with new models or endpoints

## 🎓 Learning Points

- **Iris**: Classification with numerical features
- **Digits**: Image recognition and downsampling
- **House**: Regression for continuous values
- **Sentiment**: Text classification with vectorization

---

**That's it! You now have a working ML application. Happy learning! 🚀**
