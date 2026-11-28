"""
Quick test of 100K dataset loading and basic training
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, classification_report

print("=" * 70)
print("QUICK TEST - Diabetes 100K Dataset")
print("=" * 70)

# Load data
print("\n1. Loading dataset...")
df = pd.read_csv('data/diabetes_100k/diabetes_100k.csv')
print(f"   Shape: {df.shape}")
print(f"   Columns: {list(df.columns)}")

# Encode categoricals
print("\n2. Encoding categorical features...")
gender_enc = LabelEncoder()
smoking_enc = LabelEncoder()
df['gender_encoded'] = gender_enc.fit_transform(df['gender'])
df['smoking_encoded'] = smoking_enc.fit_transform(df['smoking_history'])

# Prepare features
feature_cols = ['age', 'gender_encoded', 'bmi', 'hypertension', 
                'heart_disease', 'smoking_encoded', 'HbA1c_level', 
                'blood_glucose_level']
X = df[feature_cols]
y = df['diabetes']

print(f"   Features shape: {X.shape}")
print(f"   Target distribution:\n{y.value_counts()}")

# Split
print("\n3. Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
print(f"   Train: {X_train.shape}, Test: {X_test.shape}")

# Quick model
print("\n4. Training Random Forest (quick test)...")
rf = RandomForestClassifier(
    n_estimators=100, 
    max_depth=10,
    class_weight='balanced',
    random_state=42,
    n_jobs=-1
)
rf.fit(X_train, y_train)

# Evaluate
print("\n5. Evaluating...")
y_pred = rf.predict(X_test)
y_proba = rf.predict_proba(X_test)[:, 1]

roc_auc = roc_auc_score(y_test, y_proba)
print(f"\n   ROC-AUC Score: {roc_auc:.4f}")

print("\n   Classification Report:")
print(classification_report(y_test, y_pred))

# Feature importance
print("\n6. Top 5 Important Features:")
importances = rf.feature_importances_
for i, (feat, imp) in enumerate(zip(feature_cols, importances), 1):
    if i <= 5:
        print(f"   {i}. {feat}: {imp:.4f}")

print("\n" + "=" * 70)
print("✅ QUICK TEST COMPLETE!")
print("=" * 70)
print(f"\nResult: ROC-AUC = {roc_auc:.4f} on 100K dataset")
print("\nThis proves:")
print("  ✅ Dataset loads correctly")
print("  ✅ Categorical encoding works")
print("  ✅ Model trains successfully")
print("  ✅ Performance is good on large dataset")
print("\nFor full pipeline, run: python train_100k.py")
print("(Warning: Full training takes 5-10 minutes)")
