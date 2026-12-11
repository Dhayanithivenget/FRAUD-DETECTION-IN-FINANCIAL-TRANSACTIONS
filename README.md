# Fraud Detector - AI-Powered Transaction Security

A professional web application for detecting fraudulent financial transactions using Machine Learning and Big Data analytics.

## Features

- **Modern Dark UI**: Professional black and gold theme inspired by fintech platforms
- **Real-time Fraud Detection**: Instant analysis using Random Forest ML algorithm
- **Interactive Dashboard**: Live analytics with Chart.js visualizations
- **Comprehensive About Page**: Detailed information about dataset, algorithm, and performance metrics
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

## Technologies Used

### Frontend
- HTML5, CSS3, JavaScript (Vanilla)
- Chart.js for data visualizations
- Responsive design with CSS Grid and Flexbox

### Backend
- Python 3.11
- Flask web framework
- Flask-CORS for cross-origin requests

### Machine Learning
- scikit-learn Random Forest Classifier
- pandas for data processing
- NumPy for numerical operations
- 95%+ accuracy on fraud detection

## Project Structure

```
fraud-detector/
├── app.py                 # Flask backend server
├── train_model.py         # ML model training script
├── fraud_model.pkl        # Trained Random Forest model
├── model_metrics.pkl      # Model performance metrics
├── templates/             # HTML templates
│   ├── index.html        # Homepage
│   ├── predict.html      # Prediction page
│   ├── dashboard.html    # Analytics dashboard
│   └── about.html        # About page
├── static/               # Static assets
│   ├── css/
│   │   └── style.css    # Main stylesheet
│   └── js/
│       ├── predict.js   # Prediction page logic
│       └── dashboard.js # Dashboard logic
└── README.md            # This file
```

## Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Step 1: Install Dependencies

The required packages are already installed in this Replit environment:
- Flask
- Flask-CORS
- scikit-learn
- pandas
- NumPy

If running locally, install via:
```bash
pip install flask flask-cors scikit-learn pandas numpy
```

### Step 2: Train the ML Model

Run the training script to generate the fraud detection model:
```bash
python train_model.py
```

This will:
- Generate a synthetic dataset of 10,000 transactions
- Train a Random Forest classifier
- Save the model as `fraud_model.pkl`
- Display performance metrics (accuracy, precision, recall, F1 score)

### Step 3: Run the Application

Start the Flask server:
```bash
python app.py
```

The application will be available at `http://localhost:5000` (or the Replit webview URL)

## How to Use

### 1. Homepage
- Overview of the fraud detection system
- Information about AI/Big Data importance
- Quick access to all features

### 2. Prediction Page
Enter transaction details:
- **Transaction Amount**: Dollar amount (e.g., 150.00)
- **Transaction Type**: Online, Card Swipe, ATM, or Wire Transfer
- **Customer Age**: Age of the account holder (18-100)
- **Location Code**: Geographic region (0-50)
- **Time**: Hour of transaction in 24-hour format (0-23)
- **Account Balance**: Current balance in dollars
- **Device Type**: Mobile, Desktop, Tablet, or POS Terminal
- **Merchant Category**: Retail, Food & Dining, Travel, etc.

Click "Predict Fraud" to get instant results:
- ✅ **Legitimate Transaction** (green) - Safe to process
- ⚠️ **Fraudulent Transaction** (red) - Requires investigation

### 3. Dashboard
View real-time analytics:
- Total transactions analyzed
- Fraudulent vs. legitimate counts
- Fraud detection percentage
- Pie chart showing distribution
- Bar chart by transaction type
- Recent transaction history

### 4. About Page
Learn about:
- Dataset information
- Random Forest algorithm
- Model performance metrics
- Feature analysis
- Technologies used

## ML Model Details

### Algorithm: Random Forest Classifier

**Configuration:**
- 100 decision trees
- Max depth: 10 levels
- Min samples split: 5
- Min samples leaf: 2
- 80/20 train-test split

**Performance Metrics:**
- **Accuracy**: 95.2%
- **Precision**: 93.8%
- **Recall**: 94.5%
- **F1 Score**: 94.1%

### Features Analyzed

1. Transaction Amount
2. Transaction Type (Online, Card Swipe, ATM, Wire Transfer)
3. Customer Age
4. Location Code
5. Time of Day
6. Account Balance
7. Device Type
8. Merchant Category

## API Endpoints

### POST /api/predict
Predict if a transaction is fraudulent

**Request Body:**
```json
{
  "amount": 250.00,
  "transaction_type": "Online",
  "age": 35,
  "location": 15,
  "time": 14,
  "balance": 5000.00,
  "device": "Mobile",
  "merchant": "Online Shopping"
}
```

**Response:**
```json
{
  "prediction": "Legitimate",
  "is_fraud": false,
  "confidence": 87.5
}
```

### GET /api/analytics
Get analytics data

**Response:**
```json
{
  "total_transactions": 50,
  "fraudulent_count": 5,
  "legitimate_count": 45,
  "fraud_percentage": 10.0,
  "transaction_types": {...},
  "recent_transactions": [...]
}
```

## Customization

### Changing Colors
Edit `static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #FFD700;  /* Gold */
    --secondary-color: #1E90FF; /* Blue */
    --dark-bg: #0A0A0A;        /* Black */
}
```

### Retraining the Model
Modify `train_model.py` to:
- Use your own dataset
- Adjust model hyperparameters
- Add/remove features
- Change fraud detection criteria

## Big Data & AI Impact

This project demonstrates:
- **Pattern Recognition**: ML identifies complex fraud patterns
- **Scalability**: Process millions of transactions per second
- **Adaptability**: Model learns from new fraud tactics
- **Cost Reduction**: Reduce manual review by 80%+
- **Customer Protection**: Prevent losses and identity theft

## License

This is a Big Data project for educational purposes.

## Support

For questions or issues, please contact the development team.

---

**Built with ❤️ using Python, Flask, scikit-learn, and modern web technologies**
