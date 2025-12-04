# Configuration Guide

## Backend Configuration

### Flask Settings

Edit `backend/app.py` to modify:

```python
# Current settings:
if __name__ == '__main__':
    app.run(
        debug=True,           # Set to False in production
        host='0.0.0.0',       # Accept external connections
        port=5000             # Change to use different port
    )
```

## Model Training Configuration

Edit `ml_models/train_models.py` to customize:

### Iris Model
```python
# Change number of trees
RandomForestClassifier(n_estimators=100, random_state=42)
```

### Digit Model
```python
# Adjust train/test split
train_test_split(..., test_size=0.2, random_state=42)
```

### House Price Model
```python
# Modify synthetic data generation
n_samples = 200  # More data = better accuracy
```

### Sentiment Model
```python
# Add more training texts for better accuracy
texts = [...]
labels = [...]
```

## Frontend Configuration

### API Base URL

Edit `frontend/script.js`:

```javascript
const API_BASE_URL = 'http://localhost:5000';
// Change to: 'http://your-server.com:5000' for remote server
```

### Canvas Settings (Digit Recognition)

Edit canvas size in `frontend/index.html`:

```html
<canvas id="digit-canvas" width="280" height="280"></canvas>
<!-- Change width and height as needed -->
```

Edit drawing parameters in `frontend/script.js`:

```javascript
ctx.lineWidth = 15;           // Brush size
ctx.strokeStyle = 'black';    // Brush color
ctx.lineCap = 'round';        // Line style
```

## Security Considerations

### Production Setup

1. **Disable Debug Mode**
   ```python
   app.run(debug=False)
   ```

2. **Use HTTPS**
   - Deploy behind nginx/Apache
   - Use SSL certificates

3. **Add Authentication**
   - Implement API keys
   - Use JWT tokens

4. **Rate Limiting**
   ```python
   from flask_limiter import Limiter
   limiter = Limiter(app)
   ```

5. **Input Validation**
   - Validate all inputs
   - Sanitize user data

## Performance Optimization

### Model Loading
```python
# Cache models instead of reloading
MODELS = load_models()  # Load once on startup
```

### Batch Predictions
```python
# Add endpoint for multiple predictions
# Reduces API calls
```

### Frontend Optimization
```javascript
// Debounce canvas drawing
// Reduce redraw frequency
// Use RequestAnimationFrame
```

## Monitoring

### Add Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

@app.route('/api/iris/predict', methods=['POST'])
def predict_iris():
    logger.info('Iris prediction request received')
```

### Track Predictions

```python
# Log prediction statistics
predictions_log = []
```

## Environment Variables

Create `.env` file:

```
FLASK_ENV=development
FLASK_DEBUG=true
API_PORT=5000
API_HOST=0.0.0.0
```

Load in app:

```python
from dotenv import load_dotenv
import os

load_dotenv()
PORT = os.getenv('API_PORT', 5000)
```

---

For more advanced configurations, refer to Flask and Scikit-Learn documentation.
