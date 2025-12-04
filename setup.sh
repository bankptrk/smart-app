#!/bin/bash

# Smart ML App - Setup Script
# This script automates the setup process

echo "🤖 Smart ML App - Setup Script"
echo "=================================="
echo ""

# Check Python version
echo "✓ Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r backend/requirements.txt
echo "✓ Dependencies installed"
echo ""

# Train models
echo "🧠 Training ML models..."
echo "   This may take a moment..."
python ml_models/train_models.py
echo ""

# Verify models
if [ -f "ml_models/iris_model.pkl" ] && [ -f "ml_models/digit_model.pkl" ] && [ -f "ml_models/house_model.pkl" ] && [ -f "ml_models/sentiment_model.pkl" ]; then
    echo "✅ All models trained successfully!"
else
    echo "⚠️  Some models may not have trained correctly."
fi
echo ""

echo "=================================="
echo "✅ Setup Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Start the backend server:"
echo "   python backend/app.py"
echo ""
echo "2. In another terminal, open the frontend:"
echo "   open frontend/index.html"
echo ""
echo "   Or use a local server:"
echo "   cd frontend && python3 -m http.server 8000"
echo "   Then visit: http://localhost:8000"
echo ""
echo "Happy Learning! 🚀"
