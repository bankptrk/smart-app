/* ========================================
   Configuration
   ======================================== */

const API_BASE_URL = 'http://localhost:5000';
let canvas, ctx;
let isDrawing = false;

/* ========================================
   Initialize
   ======================================== */

document.addEventListener('DOMContentLoaded', function () {
  // Initialize digit canvas
  canvas = document.getElementById('digit-canvas');
  ctx = canvas.getContext('2d');

  // Set canvas to white background
  ctx.fillStyle = 'white';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Add canvas event listeners
  canvas.addEventListener('mousedown', startDrawing);
  canvas.addEventListener('mousemove', draw);
  canvas.addEventListener('mouseup', stopDrawing);
  canvas.addEventListener('mouseout', stopDrawing);

  // Touch support
  canvas.addEventListener('touchstart', handleTouch);
  canvas.addEventListener('touchmove', handleTouch);
  canvas.addEventListener('touchend', stopDrawing);

  console.log('Smart ML App initialized');
});

/* ========================================
   Model Switching
   ======================================== */

function switchModel(modelName) {
  // Hide all sections
  document.querySelectorAll('.model-section').forEach((section) => {
    section.classList.remove('active');
  });

  // Show selected section
  document.getElementById(modelName + '-model').classList.add('active');

  // Update active button
  document.querySelectorAll('.nav-btn').forEach((btn) => {
    btn.classList.remove('active');
  });
  event.target.classList.add('active');
}

/* ========================================
   Canvas Drawing (Digit Recognition)
   ======================================== */

function startDrawing(e) {
  isDrawing = true;
  const rect = canvas.getBoundingClientRect();
  const x = e.clientX - rect.left;
  const y = e.clientY - rect.top;
  ctx.beginPath();
  ctx.moveTo(x, y);
}

function draw(e) {
  if (!isDrawing) return;

  const rect = canvas.getBoundingClientRect();
  const x = e.clientX - rect.left;
  const y = e.clientY - rect.top;

  ctx.lineWidth = 15;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.strokeStyle = 'black';
  ctx.lineTo(x, y);
  ctx.stroke();
}

function stopDrawing() {
  isDrawing = false;
  ctx.closePath();
}

function handleTouch(e) {
  e.preventDefault();
  const touch = e.touches[0];
  const mouseEvent = new MouseEvent(
    e.type === 'touchstart' ? 'mousedown' : 'mousemove',
    {
      clientX: touch.clientX,
      clientY: touch.clientY,
    }
  );
  canvas.dispatchEvent(mouseEvent);
}

function clearCanvas() {
  ctx.fillStyle = 'white';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  document.getElementById('digit-result').classList.add('hidden');
}

/* ========================================
   API Calls
   ======================================== */

async function makeRequest(endpoint, data) {
  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    alert(
      'Error connecting to API. Make sure the backend is running on port 5000'
    );
    return null;
  }
}

/* ========================================
   Iris Flower Prediction
   ======================================== */

async function predictIris() {
  const data = {
    sepal_length: parseFloat(
      document.getElementById('iris-sepal-length').value
    ),
    sepal_width: parseFloat(document.getElementById('iris-sepal-width').value),
    petal_length: parseFloat(
      document.getElementById('iris-petal-length').value
    ),
    petal_width: parseFloat(document.getElementById('iris-petal-width').value),
  };

  const result = await makeRequest('/api/iris/predict', data);

  if (result && result.success) {
    displayIrisResult(result);
  }
}

function displayIrisResult(result) {
  document.getElementById('iris-prediction').textContent = result.prediction;
  document.getElementById('iris-confidence').textContent =
    (result.confidence * 100).toFixed(2) + '%';

  // Display probabilities
  const probsDiv = document.getElementById('iris-probs');
  probsDiv.innerHTML = '<h4>Confidence by Species</h4>';

  for (const [species, prob] of Object.entries(result.probabilities)) {
    const percentage = (prob * 100).toFixed(2);
    probsDiv.innerHTML += `
            <div class="probability-item">
                <span class="probability-label">${species}</span>
                <div class="probability-bar">
                    <div class="probability-fill" style="width: ${percentage}%"></div>
                </div>
                <span class="probability-value">${percentage}%</span>
            </div>
        `;
  }

  document.getElementById('iris-result').classList.remove('hidden');
}

/* ========================================
   Digit Recognition Prediction
   ======================================== */

async function predictDigit() {
  // Get pixel data from canvas
  const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
  const data = imageData.data;

  // Convert to grayscale and normalize (28x28 would be ideal, but we'll work with 280x280 and downsample)
  const pixels = [];
  for (let i = 0; i < data.length; i += 4) {
    // Convert to grayscale
    const gray = (data[i] + data[i + 1] + data[i + 2]) / 3;
    // Invert (0 = white, 255 = black in the training data)
    pixels.push(255 - gray);
  }

  // Downsample from 280x280 to 8x8 (64 pixels)
  const downsampled = downsampleImage(pixels, 280, 280, 8, 8);

  // Normalize to 0-16 range (like MNIST)
  const normalized = downsampled.map((p) => Math.round((p / 255) * 16));

  const data_payload = {
    pixels: normalized,
  };

  const result = await makeRequest('/api/digit/predict', data_payload);

  if (result && result.success) {
    displayDigitResult(result);
  }
}

function downsampleImage(pixels, fromWidth, fromHeight, toWidth, toHeight) {
  const downsampled = new Array(toWidth * toHeight).fill(0);
  const blockWidth = fromWidth / toWidth;
  const blockHeight = fromHeight / toHeight;

  for (let y = 0; y < toHeight; y++) {
    for (let x = 0; x < toWidth; x++) {
      let sum = 0;
      let count = 0;

      for (let by = 0; by < blockHeight; by++) {
        for (let bx = 0; bx < blockWidth; bx++) {
          const px = Math.floor(x * blockWidth + bx);
          const py = Math.floor(y * blockHeight + by);
          const idx = py * fromWidth + px;

          if (idx < pixels.length) {
            sum += pixels[idx];
            count++;
          }
        }
      }

      downsampled[y * toWidth + x] = count > 0 ? sum / count : 0;
    }
  }

  return downsampled;
}

function displayDigitResult(result) {
  document.getElementById('digit-prediction').textContent = result.prediction;
  document.getElementById('digit-confidence').textContent =
    (result.confidence * 100).toFixed(2) + '%';

  // Display probabilities
  const probsDiv = document.getElementById('digit-probs');
  probsDiv.innerHTML = '<h4>Confidence by Digit</h4>';

  for (let i = 0; i < 10; i++) {
    const prob = result.probabilities[i] || 0;
    const percentage = (prob * 100).toFixed(2);
    probsDiv.innerHTML += `
            <div class="probability-item">
                <span class="probability-label">Digit ${i}</span>
                <div class="probability-bar">
                    <div class="probability-fill" style="width: ${percentage}%"></div>
                </div>
                <span class="probability-value">${percentage}%</span>
            </div>
        `;
  }

  document.getElementById('digit-result').classList.remove('hidden');
}

/* ========================================
   House Price Prediction
   ======================================== */

async function predictHouse() {
  const data = {
    size_sqft: parseFloat(document.getElementById('house-size').value),
    bedrooms: parseInt(document.getElementById('house-bedrooms').value),
    bathrooms: parseFloat(document.getElementById('house-bathrooms').value),
    age_years: parseInt(document.getElementById('house-age').value),
  };

  const result = await makeRequest('/api/house/predict', data);

  if (result && result.success) {
    displayHouseResult(result);
  }
}

function displayHouseResult(result) {
  const price = result.predicted_price.toFixed(2);
  document.getElementById('house-prediction').textContent = `$${parseFloat(
    price
  ).toLocaleString()}`;
  document.getElementById('house-result').classList.remove('hidden');
}

/* ========================================
   Sentiment Analysis Prediction
   ======================================== */

async function predictSentiment() {
  const text = document.getElementById('sentiment-text').value.trim();

  if (text.length === 0) {
    alert('Please enter some text to analyze');
    return;
  }

  const data = {
    text: text,
  };

  const result = await makeRequest('/api/sentiment/predict', data);

  if (result && result.success) {
    displaySentimentResult(result);
  }
}

function displaySentimentResult(result) {
  const sentimentEmoji = result.sentiment === 'Positive' ? '😊' : '😞';
  document.getElementById(
    'sentiment-prediction'
  ).textContent = `${sentimentEmoji} ${result.sentiment}`;
  document.getElementById('sentiment-confidence').textContent =
    (result.confidence * 100).toFixed(2) + '%';

  // Display probabilities
  const probsDiv = document.getElementById('sentiment-probs');
  probsDiv.innerHTML = '<h4>Sentiment Probabilities</h4>';

  const sentiments = [
    { label: 'Negative', key: 'negative', emoji: '😞' },
    { label: 'Positive', key: 'positive', emoji: '😊' },
  ];

  sentiments.forEach((sent) => {
    const prob = result.probabilities[sent.key] || 0;
    const percentage = (prob * 100).toFixed(2);
    probsDiv.innerHTML += `
            <div class="probability-item">
                <span class="probability-label">${sent.emoji} ${sent.label}</span>
                <div class="probability-bar">
                    <div class="probability-fill" style="width: ${percentage}%"></div>
                </div>
                <span class="probability-value">${percentage}%</span>
            </div>
        `;
  });

  document.getElementById('sentiment-result').classList.remove('hidden');
}

/* ========================================
   Utilities
   ======================================== */

function formatCurrency(value) {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(value);
}
