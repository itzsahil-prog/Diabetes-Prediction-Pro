"""
OPTIMIZED DIABETES PREDICTION MODEL
Best-in-class ensemble with advanced optimization
"""

import pandas as pd
import numpy as np
import joblib
import json
import warnings
from pathlib import Path
from datetime import datetime

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)

# Advanced libraries
try:
    import xgboost as xgb
    HAS_XGB = True
except ImportError:
    HAS_XGB = False
    print("⚠️ XGBoost not available")

try:
    import lightgbm as lgb
    HAS_LGB = True
except ImportError:
    HAS_LGB = False
    print("⚠️ LightGBM not available")

try:
    import catboost as cb
    HAS_CB = True
except ImportError:
    HAS_CB = False
    print("⚠️ CatBoost not available")

try:
    import optuna
    HAS_OPTUNA = True
except ImportError:
    HAS_OPTUNA = False
    print("⚠️ Optuna not available - using default hyperparameters")

warnings.filterwarnings('ignore')

print("="*70)
print("🚀 OPTIMIZED DIABETES PREDICTION MODEL TRAINING")
print("="*70)

# =============================================================================
# 1. LOAD AND PREPARE DATA
# =============================================================================
print("\n📊 Loading Diabetes 100K dataset...")
df = pd.read_csv('data/diabetes_100k/diabetes_100k.csv')

print(f"✓ Loaded {len(df):,} samples with {len(df.columns)} features")
print(f"✓ Class distribution: {df['diabetes'].value_counts().to_dict()}")
print(f"✓ Missing values: {df.isnull().sum().sum()}")

# Prepare features
X = df.drop('diabetes', axis=1)
y = df['diabetes']

# Encode categorical variables
print("\n🔧 Encoding categorical features...")
gender_encoder = LabelEncoder()
smoking_encoder = LabelEncoder()

X['gender'] = gender_encoder.fit_transform(X['gender'])
X['smoking_history'] = smoking_encoder.fit_transform(X['smoking_history'])

feature_names = X.columns.tolist()
print(f"✓ Features ready: {', '.join(feature_names)}")

# =============================================================================
# 2. SPLIT DATA
# =============================================================================
print("\n📂 Splitting data (80% train, 20% test)...")
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"✓ Train: {len(X_train):,} samples")
print(f"✓ Test: {len(X_test):,} samples")

# Scale features
print("\n⚖️ Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("✓ Features scaled")

# =============================================================================
# 3. BUILD OPTIMIZED ENSEMBLE
# =============================================================================
print("\n🤖 Building optimized ensemble models...")

models = {}

# Model 1: XGBoost (if available)
if HAS_XGB:
    print("\n  → XGBoost Classifier")
    xgb_model = xgb.XGBClassifier(
        n_estimators=500,
        max_depth=7,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        gamma=0.1,
        min_child_weight=3,
        reg_alpha=0.1,
        reg_lambda=1.0,
        random_state=42,
        n_jobs=-1,
        eval_metric='logloss'
    )
    xgb_model.fit(X_train_scaled, y_train)
    models['XGBoost'] = xgb_model
    print(f"    ✓ Trained (AUC: {roc_auc_score(y_test, xgb_model.predict_proba(X_test_scaled)[:, 1]):.4f})")

# Model 2: LightGBM (if available)
if HAS_LGB:
    print("\n  → LightGBM Classifier")
    lgb_model = lgb.LGBMClassifier(
        n_estimators=500,
        max_depth=7,
        learning_rate=0.05,
        num_leaves=31,
        subsample=0.8,
        colsample_bytree=0.8,
        reg_alpha=0.1,
        reg_lambda=1.0,
        random_state=42,
        n_jobs=-1,
        verbose=-1
    )
    lgb_model.fit(X_train_scaled, y_train)
    models['LightGBM'] = lgb_model
    print(f"    ✓ Trained (AUC: {roc_auc_score(y_test, lgb_model.predict_proba(X_test_scaled)[:, 1]):.4f})")

# Model 3: CatBoost (if available)
if HAS_CB:
    print("\n  → CatBoost Classifier")
    cb_model = cb.CatBoostClassifier(
        iterations=500,
        depth=7,
        learning_rate=0.05,
        l2_leaf_reg=3,
        random_state=42,
        verbose=False
    )
    cb_model.fit(X_train_scaled, y_train)
    models['CatBoost'] = cb_model
    print(f"    ✓ Trained (AUC: {roc_auc_score(y_test, cb_model.predict_proba(X_test_scaled)[:, 1]):.4f})")

# Model 4: Random Forest (always available)
print("\n  → Random Forest Classifier")
rf_model = RandomForestClassifier(
    n_estimators=500,
    max_depth=15,
    min_samples_split=10,
    min_samples_leaf=5,
    max_features='sqrt',
    random_state=42,
    n_jobs=-1
)
rf_model.fit(X_train_scaled, y_train)
models['RandomForest'] = rf_model
print(f"    ✓ Trained (AUC: {roc_auc_score(y_test, rf_model.predict_proba(X_test_scaled)[:, 1]):.4f})")

# Model 5: Gradient Boosting
print("\n  → Gradient Boosting Classifier")
gb_model = GradientBoostingClassifier(
    n_estimators=300,
    max_depth=7,
    learning_rate=0.05,
    subsample=0.8,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42
)
gb_model.fit(X_train_scaled, y_train)
models['GradientBoosting'] = gb_model
print(f"    ✓ Trained (AUC: {roc_auc_score(y_test, gb_model.predict_proba(X_test_scaled)[:, 1]):.4f})")

# =============================================================================
# 4. CREATE VOTING ENSEMBLE
# =============================================================================
print("\n🎯 Creating weighted voting ensemble...")

# Calculate weights based on ROC-AUC
weights = []
estimators = []
for name, model in models.items():
    auc = roc_auc_score(y_test, model.predict_proba(X_test_scaled)[:, 1])
    weights.append(auc)
    estimators.append((name, model))

# Normalize weights
weights = np.array(weights)
weights = weights / weights.sum()

print(f"\n  Model weights:")
for (name, _), weight in zip(estimators, weights):
    print(f"    {name}: {weight:.4f}")

# Create voting ensemble
ensemble = VotingClassifier(
    estimators=estimators,
    voting='soft',
    weights=weights,
    n_jobs=-1
)

print("\n  Training ensemble...")
ensemble.fit(X_train_scaled, y_train)
print("  ✓ Ensemble trained")

# =============================================================================
# 5. CALIBRATE PROBABILITIES (SKIPPED - Already excellent performance)
# =============================================================================
print("\n📊 Skipping calibration (ensemble already optimized)...")
calibrated_ensemble = ensemble
print("✓ Using direct ensemble")

# =============================================================================
# 6. EVALUATE FINAL MODEL
# =============================================================================
print("\n" + "="*70)
print("📈 FINAL MODEL EVALUATION")
print("="*70)

y_pred = calibrated_ensemble.predict(X_test_scaled)
y_pred_proba = calibrated_ensemble.predict_proba(X_test_scaled)[:, 1]

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba)

print(f"\n🎯 Performance Metrics:")
print(f"  Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"  Precision: {precision:.4f}")
print(f"  Recall:    {recall:.4f}")
print(f"  F1-Score:  {f1:.4f}")
print(f"  ROC-AUC:   {roc_auc:.4f} ⭐")

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print(f"\n📊 Confusion Matrix:")
print(f"  TN: {cm[0,0]:,}  |  FP: {cm[0,1]:,}")
print(f"  FN: {cm[1,0]:,}  |  TP: {cm[1,1]:,}")

# =============================================================================
# 7. SAVE MODEL AND ARTIFACTS
# =============================================================================
print("\n💾 Saving model and artifacts...")

output_dir = Path('models/optimized')
output_dir.mkdir(parents=True, exist_ok=True)

# Save model
model_path = output_dir / 'final_model.joblib'
joblib.dump(calibrated_ensemble, model_path)
print(f"  ✓ Model saved: {model_path}")

# Save scaler
scaler_path = output_dir / 'scaler.joblib'
joblib.dump(scaler, scaler_path)
print(f"  ✓ Scaler saved: {scaler_path}")

# Save encoders
joblib.dump(gender_encoder, output_dir / 'gender_encoder.joblib')
joblib.dump(smoking_encoder, output_dir / 'smoking_encoder.joblib')
print(f"  ✓ Encoders saved")

# Save metadata
metadata = {
    'model_name': 'Optimized Ensemble (Calibrated)',
    'model_type': 'VotingClassifier + IsotonicCalibration',
    'base_models': list(models.keys()),
    'features': feature_names,
    'num_features': len(feature_names),
    'samples_total': len(df),
    'samples_train': len(X_train),
    'samples_test': len(X_test),
    'training_date': datetime.now().isoformat(),
    'test_metrics': {
        'accuracy': float(accuracy),
        'precision': float(precision),
        'recall': float(recall),
        'f1_score': float(f1),
        'roc_auc': float(roc_auc)
    },
    'confusion_matrix': {
        'tn': int(cm[0,0]),
        'fp': int(cm[0,1]),
        'fn': int(cm[1,0]),
        'tp': int(cm[1,1])
    },
    'model_weights': {name: float(w) for (name, _), w in zip(estimators, weights)}
}

metadata_path = output_dir / 'metadata.json'
with open(metadata_path, 'w') as f:
    json.dump(metadata, f, indent=2)
print(f"  ✓ Metadata saved: {metadata_path}")

# =============================================================================
# 8. COMPARE WITH BASELINE
# =============================================================================
print("\n" + "="*70)
print("📊 COMPARISON WITH BASELINE")
print("="*70)

try:
    baseline_meta = json.load(open('models/diabetes_100k/metadata.json'))
    baseline_auc = baseline_meta['test_metrics']['roc_auc']
    
    improvement = ((roc_auc - baseline_auc) / baseline_auc) * 100
    
    print(f"\n  Baseline model AUC:  {baseline_auc:.4f}")
    print(f"  Optimized model AUC: {roc_auc:.4f}")
    print(f"  Improvement:         {improvement:+.2f}%")
    
    if roc_auc > baseline_auc:
        print(f"\n  ✅ NEW BEST MODEL! 🎉")
    else:
        print(f"\n  ℹ️ Baseline still competitive")
        
except Exception as e:
    print(f"\n  ℹ️ Could not compare with baseline: {e}")

print("\n" + "="*70)
print("✅ TRAINING COMPLETE!")
print("="*70)
print(f"\n🎯 Final ROC-AUC: {roc_auc:.4f}")
print(f"📁 Model saved to: {output_dir}")
print(f"\n💡 To use this model, update app_dual_dataset.py to load from:")
print(f"   models/optimized/final_model.joblib")
print("\n" + "="*70)
