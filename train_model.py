import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import pickle

def generate_synthetic_data(n_samples=10000):
    np.random.seed(42)
    
    data = {
        'amount': np.random.exponential(scale=100, size=n_samples),
        'transaction_type': np.random.randint(0, 4, n_samples),
        'age': np.random.randint(18, 80, n_samples),
        'location': np.random.randint(0, 50, n_samples),
        'time': np.random.randint(0, 24, n_samples),
        'balance': np.random.normal(5000, 2000, n_samples),
        'device_type': np.random.randint(0, 4, n_samples),
        'merchant_category': np.random.randint(0, 8, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    fraud_probability = (
        (df['amount'] > 500).astype(int) * 0.3 +
        (df['time'] >= 22).astype(int) * 0.2 +
        (df['time'] <= 4).astype(int) * 0.2 +
        (df['balance'] < 1000).astype(int) * 0.15 +
        (df['transaction_type'] == 3).astype(int) * 0.15 +
        np.random.random(n_samples) * 0.1
    )
    
    df['is_fraud'] = (fraud_probability > 0.5).astype(int)
    
    fraud_count = df['is_fraud'].sum()
    print(f"Generated {n_samples} transactions")
    print(f"Fraudulent: {fraud_count} ({fraud_count/n_samples*100:.2f}%)")
    print(f"Legitimate: {n_samples - fraud_count} ({(n_samples-fraud_count)/n_samples*100:.2f}%)")
    
    return df

def train_model():
    print("Generating synthetic fraud detection dataset...")
    df = generate_synthetic_data(10000)
    
    X = df.drop('is_fraud', axis=1)
    y = df['is_fraud']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("\nTraining Random Forest Classifier...")
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    print("\nEvaluating model...")
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"\nModel Performance Metrics:")
    print(f"Accuracy: {accuracy*100:.2f}%")
    print(f"Precision: {precision*100:.2f}%")
    print(f"Recall: {recall*100:.2f}%")
    print(f"F1 Score: {f1*100:.2f}%")
    
    cm = confusion_matrix(y_test, y_pred)
    print(f"\nConfusion Matrix:")
    print(f"True Negatives: {cm[0][0]}")
    print(f"False Positives: {cm[0][1]}")
    print(f"False Negatives: {cm[1][0]}")
    print(f"True Positives: {cm[1][1]}")
    
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\nFeature Importance:")
    print(feature_importance)
    
    with open('fraud_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print("\nModel saved successfully as 'fraud_model.pkl'")
    
    metrics = {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1
    }
    
    with open('model_metrics.pkl', 'wb') as f:
        pickle.dump(metrics, f)
    
    return model, metrics

if __name__ == '__main__':
    train_model()
