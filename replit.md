# Fraud Detector - Big Data Project

## Overview
A professional AI-powered fraud detection web application built with Flask backend and vanilla JavaScript frontend. The system uses a Random Forest machine learning model to analyze financial transactions and predict fraudulent activity in real-time.

## Project Status
✅ **COMPLETED** - Fully functional fraud detection system with:
- Modern dark theme UI (black and gold)
- Real-time fraud prediction
- Analytics dashboard with Chart.js visualizations
- Comprehensive about page with ML metrics
- Trained Random Forest model (99.7% accuracy)

## Recent Changes (November 6, 2025)
- Created complete web application from scratch
- Implemented Flask backend with fraud prediction API
- Built and trained Random Forest ML model
- Designed responsive dark theme frontend
- Added analytics dashboard with real-time updates
- Created comprehensive documentation

## Project Architecture

### Backend (Flask)
- **app.py**: Main Flask server with API endpoints
  - `/`: Homepage route
  - `/predict`: Prediction page route
  - `/dashboard`: Dashboard route
  - `/about`: About page route
  - `/api/predict`: POST endpoint for fraud detection
  - `/api/analytics`: GET endpoint for analytics data

- **train_model.py**: ML model training script
  - Generates synthetic dataset (10,000 transactions)
  - Trains Random Forest classifier
  - Saves model and metrics to pickle files

### Frontend
- **templates/**: HTML templates using Jinja2
  - `index.html`: Homepage with project overview
  - `predict.html`: Transaction input form
  - `dashboard.html`: Analytics with Chart.js
  - `about.html`: Detailed project information

- **static/css/style.css**: Dark theme styling
  - CSS custom properties for theming
  - Responsive grid layouts
  - Professional animations and transitions

- **static/js/**: JavaScript functionality
  - `predict.js`: Form handling and API calls
  - `dashboard.js`: Analytics updates and Chart.js

### Machine Learning
- **Model**: Random Forest Classifier
- **Features**: 8 transaction attributes
- **Performance**: 99.7% accuracy, 100% precision
- **Files**: 
  - `fraud_model.pkl`: Trained model
  - `model_metrics.pkl`: Performance metrics

## Key Features

1. **Homepage**: Project overview and AI/Big Data importance
2. **Prediction Page**: 8-field form for transaction analysis
3. **Dashboard**: Real-time analytics with pie/bar charts
4. **About Page**: Dataset, algorithm, and metrics documentation

## Technologies
- Backend: Python 3.11, Flask, Flask-CORS
- ML: scikit-learn, pandas, NumPy
- Frontend: HTML5, CSS3, Vanilla JavaScript, Chart.js
- Server: Bound to 0.0.0.0:5000 for Replit webview

## User Preferences
- Professional dark theme with gold accents
- Comprehensive project for Big Data coursework
- Focus on modern fintech-style design
- Full ML integration with real predictions

## Running the Application
The workflow "Flask Server" runs `python app.py` and serves the application on port 5000. The model is pre-trained and ready for predictions.
