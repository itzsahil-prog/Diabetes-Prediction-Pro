"""
Simple training for 100K dataset - Creates working models for Streamlit
"""
import pandas as pd
import numpy as np
import joblib
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score, f1_score, precision_score, recall_score, accuracy_score

print("=" * 70)
print("Training Diabetes 100K Dataset - Simple Pipeline")
print("=" * 70)

# Create directories
os.makedirs('models/diabetes_100k', exist_ok=True)
os.makedirs('artifacts/diabetes_100k', exist_ok=True)

# Load data
print("\n1. Loading dataset...")
df = pd.read_csv('data/diabetes_100k/diabetes_100k.csv')
print(f"   Shape: {df.shape}")

# Encode categoricals
print("\n2. Encoding features...")
gender_enc = LabelEncoder()
smoking_enc = LabelEncoder()
df['gender_encoded'] = gender_enc.fit_transform(df['gender'])
df['smoking_encoded'] = smoking_enc.fit_transform(df['smoking_history'])

# Save encoders
joblib.dump(gender_enc, 'models/diabetes_100k/gender_encoder.joblib')
joblib.dump(smoking_enc, 'models/diabetes_100k/smoking_encoder.joblib')

# Features
feature_cols = ['age', 'gender_encoded', 'bmi', 'hypertension', 
                'heart_disease', 'smoking_encoded', 'HbA1c_level', 
                'blood_glucose_level']
X = df[feature_cols]
y = df['diabetes']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
print(f"   Train: {X_train.shape}, Test: {X_test.shape}")

# Train model
print("\n3. Training Random Forest...")
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        class_weight='balanced',
        random_state=42,
        n_jobs=-1
    ))
])

pipeline.fit(X_train, y_train)
print("   Training complete!")

# Evaluate
print("\n4. Evaluating...")
y_pred = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:, 1]

metrics = {
    'roc_auc': float(roc_auc_score(y_test, y_proba)),
    'accuracy': float(accuracy_score(y_test, y_pred)),
    'f1': float(f1_score(y_test, y_pred)),
    'precision': float(precision_score(y_test, y_pred)),
    'recall': float(recall_score(y_test, y_pred))
}

print(f"   ROC-AUC:   {metrics['roc_auc']:.4f}")
print(f"   Accuracy:  {metrics['accuracy']:.4f}")
print(f"   F1 Score:  {metrics['f1']:.4f}")
print(f"   Precision: {metrics['precision']:.4f}")
print(f"   Recall:    {metrics['recall']:.4f}")

# Save model
print("\n5. Saving artifacts...")
joblib.dump(pipeline, 'models/diabetes_100k/final_model.joblib')

# Save metadata
metadata = {
    'dataset': 'Diabetes 100K',
    'samples': len(df),
    'features': feature_cols,
    'best_model_name': 'RandomForest',
    'test_metrics': metrics,
    'feature_stats': {
        'means': X.mean().to_dict(),
        'stds': X.std().to_dict(),
        'min': X.min().to_dict(),
        'max': X.max().to_dict()
    },
    'gender_mapping': dict(enumerate(gender_enc.classes_)),
    'smoking_mapping': dict(enumerate(smoking_enc.classes_))
}

with open('artifacts/diabetes_100k/metadata.json', 'w') as f:
    json.dump(metadata, f, indent=2)

print("   Saved:")
print("   - models/diabetes_100k/final_model.joblib")
print("   - models/diabetes_100k/gender_encoder.joblib")
print("   - models/diabetes_100k/smoking_encoder.joblib")
print("   - artifacts/diabetes_100k/metadata.json")

print("\n" + "=" * 70)
print("TRAINING COMPLETE!")
print("=" * 70)
print(f"\nFinal Performance: ROC-AUC = {metrics['roc_auc']:.4f}")
print("\nModels ready for Streamlit app!")
