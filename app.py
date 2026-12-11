from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

MODEL_PATH = 'fraud_model.pkl'
analytics_data = {
    'total_transactions': 0,
    'fraudulent_count': 0,
    'legitimate_count': 0,
    'transaction_history': []
}

try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Model file not found. Please train the model first by running train_model.py")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict')
def predict_page():
    return render_template('predict.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/predict', methods=['POST'])
def predict_fraud():
    if model is None:
        return jsonify({'error': 'Model not loaded. Please train the model first.'}), 500
    
    try:
        data = request.json
        
        transaction_type_map = {
            'Online': 0,
            'Card Swipe': 1,
            'ATM': 2,
            'Wire Transfer': 3
        }
        
        device_type_map = {
            'Mobile': 0,
            'Desktop': 1,
            'Tablet': 2,
            'POS Terminal': 3
        }
        
        merchant_category_map = {
            'Retail': 0,
            'Food & Dining': 1,
            'Travel': 2,
            'Entertainment': 3,
            'Healthcare': 4,
            'Online Shopping': 5,
            'Gas Station': 6,
            'Grocery': 7
        }
        
        features = np.array([[
            float(data['amount']),
            transaction_type_map.get(data['transaction_type'], 0),
            int(data['age']),
            float(data['location']),
            int(data['time']),
            float(data['balance']),
            device_type_map.get(data['device'], 0),
            merchant_category_map.get(data['merchant'], 0)
        ]])
        
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        is_fraud = bool(prediction == 1)
        confidence = float(probability[1] if is_fraud else probability[0])
        
        analytics_data['total_transactions'] += 1
        if is_fraud:
            analytics_data['fraudulent_count'] += 1
        else:
            analytics_data['legitimate_count'] += 1
        
        transaction_record = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'amount': float(data['amount']),
            'type': data['transaction_type'],
            'is_fraud': is_fraud,
            'confidence': confidence
        }
        analytics_data['transaction_history'].append(transaction_record)
        
        if len(analytics_data['transaction_history']) > 100:
            analytics_data['transaction_history'] = analytics_data['transaction_history'][-100:]
        
        return jsonify({
            'prediction': 'Fraudulent' if is_fraud else 'Legitimate',
            'is_fraud': is_fraud,
            'confidence': round(confidence * 100, 2)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    fraud_percentage = 0
    if analytics_data['total_transactions'] > 0:
        fraud_percentage = (analytics_data['fraudulent_count'] / analytics_data['total_transactions']) * 100
    
    transaction_types = {}
    for trans in analytics_data['transaction_history']:
        trans_type = trans['type']
        if trans_type not in transaction_types:
            transaction_types[trans_type] = {'total': 0, 'fraud': 0}
        transaction_types[trans_type]['total'] += 1
        if trans['is_fraud']:
            transaction_types[trans_type]['fraud'] += 1
    
    return jsonify({
        'total_transactions': analytics_data['total_transactions'],
        'fraudulent_count': analytics_data['fraudulent_count'],
        'legitimate_count': analytics_data['legitimate_count'],
        'fraud_percentage': round(fraud_percentage, 2),
        'transaction_types': transaction_types,
        'recent_transactions': analytics_data['transaction_history'][-10:]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
