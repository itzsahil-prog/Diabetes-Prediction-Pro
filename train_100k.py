"""
Training Pipeline for Diabetes 100K Dataset
============================================

Adapts the main training pipeline for the 100,000-sample Kaggle dataset.

Key differences from train.py (Pima):
- 100K samples (130x larger than Pima)
- 8 features (age, gender, BMI, hypertension, heart disease, smoking, HbA1c, glucose)
- Imbalanced: 91.5% no diabetes, 8.5% diabetes (needs SMOTE or class weights)
- Categorical features: gender, smoking_history (need encoding)
- No missing values (clean dataset!)

Expected performance: ROC-AUC 0.87-0.92 (better than Pima due to more data + HbA1c)
"""

import json
import warnings
import joblib
import numpy as np
import pandas as pd
import shap

from sklearn.model_selection import (
    train_test_split, StratifiedKFold, cross_validate, RandomizedSearchCV
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import (
    roc_auc_score, f1_score, precision_score, recall_score,
    accuracy_score, classification_report, confusion_matrix
)
from xgboost import XGBClassifier

warnings.filterwarnings("ignore")
RANDOM_STATE = 42

# Features for 100K dataset (different from Pima!)
FEATURES = ['age', 'gender', 'bmi', 'hypertension', 'heart_disease', 
            'smoking_history', 'HbA1c_level', 'blood_glucose_level']
TARGET = 'diabetes'


def load_and_prepare_data():
    """Load 100K dataset and encode categorical features"""
    print("Loading Diabetes 100K dataset...")
    df = pd.read_csv('data/diabetes_100k/diabetes_100k.csv')
    
    print(f"Original shape: {df.shape}")
    print(f"Target distribution:\n{df[TARGET].value_counts()}")
    
    # Encode categorical features
    # Gender: Female/Male/Other → 0/1/2
    gender_encoder = LabelEncoder()
    df['gender_encoded'] = gender_encoder.fit_transform(df['gender'])
    
    # Smoking history: never/former/current/No Info/not current/ever → 0-5
    smoking_encoder = LabelEncoder()
    df['smoking_encoded'] = smoking_encoder.fit_transform(df['smoking_history'])
    
    # Save encoders for later use
    joblib.dump(gender_encoder, 'models/diabetes_100k/gender_encoder.joblib')
    joblib.dump(smoking_encoder, 'models/diabetes_100k/smoking_encoder.joblib')
    
    # Create feature matrix with encoded columns
    feature_cols = ['age', 'gender_encoded', 'bmi', 'hypertension', 
                    'heart_disease', 'smoking_encoded', 'HbA1c_level', 
                    'blood_glucose_level']
    
    X = df[feature_cols]
    y = df[TARGET]
    
    print(f"Features shape: {X.shape}")
    print(f"Class imbalance: {y.value_counts(normalize=True).to_dict()}")
    
    return X, y, feature_cols, gender_encoder, smoking_encoder


def build_pipeline(model):
    """Simple pipeline: scale then model (no imputation needed - clean data!)"""
    return Pipeline([
        ("scaler", StandardScaler()),
        ("model", model),
    ])


# Same model zoo as train.py
MODEL_ZOO = {
    "LogisticRegression": LogisticRegression(max_iter=2000, random_state=RANDOM_STATE, 
                                              class_weight='balanced'),  # Handle imbalance
    "RandomForest": RandomForestClassifier(random_state=RANDOM_STATE, class_weight='balanced'),
    "GradientBoosting": GradientBoostingClassifier(random_state=RANDOM_STATE),
    "XGBoost": XGBClassifier(eval_metric="logloss", random_state=RANDOM_STATE, 
                              scale_pos_weight=10, use_label_encoder=False),  # 91/9 imbalance
    "SVM": SVC(probability=True, random_state=RANDOM_STATE, class_weight='balanced'),
}

PARAM_SPACES = {
    "RandomForest": {
        "model__n_estimators": [200, 300, 400],
        "model__max_depth": [5, 10, 15, 20],
        "model__min_samples_split": [2, 5, 10],
        "model__min_samples_leaf": [1, 2, 4],
    },
    "GradientBoosting": {
        "model__n_estimators": [100, 200, 300],
        "model__learning_rate": [0.01, 0.05, 0.1],
        "model__max_depth": [3, 5, 7],
        "model__subsample": [0.8, 1.0],
    },
    "XGBoost": {
        "model__n_estimators": [200, 300, 400],
        "model__max_depth": [3, 5, 7, 9],
        "model__learning_rate": [0.01, 0.05, 0.1],
        "model__subsample": [0.8, 1.0],
        "model__colsample_bytree": [0.8, 1.0],
    },
    "LogisticRegression": {
        "model__C": [0.01, 0.1, 1, 10, 100],
        "model__penalty": ["l2"],
    },
    "SVM": {
        "model__C": [0.1, 1, 10],
        "model__gamma": ["scale", 0.01, 0.1],
    },
}

SCORING = {
    "roc_auc": "roc_auc",
    "f1": "f1",
    "precision": "precision",
    "recall": "recall",
    "accuracy": "accuracy",
}


def screen_models(X_train, y_train):
    """5-fold CV screening"""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    results = {}
    for name, model in MODEL_ZOO.items():
        pipe = build_pipeline(model)
        scores = cross_validate(pipe, X_train, y_train, cv=cv, scoring=SCORING, n_jobs=-1)
        results[name] = {k: float(np.mean(v)) for k, v in scores.items() if k.startswith("test_")}
        print(f"  {name:20s} ROC-AUC={results[name]['test_roc_auc']:.4f}  "
              f"F1={results[name]['test_f1']:.4f}  Recall={results[name]['test_recall']:.4f}")
    return results


def tune_model(name, X_train, y_train, n_iter=30):
    """RandomizedSearchCV hyperparameter tuning"""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    pipe = build_pipeline(MODEL_ZOO[name])
    search = RandomizedSearchCV(
        pipe, PARAM_SPACES[name], n_iter=n_iter, scoring="roc_auc",
        cv=cv, random_state=RANDOM_STATE, n_jobs=-1, refit=True,
    )
    search.fit(X_train, y_train)
    return search.best_estimator_, search.best_params_, search.best_score_


def evaluate_on_test(pipe, X_test, y_test):
    proba = pipe.predict_proba(X_test)[:, 1]
    preds = pipe.predict(X_test)
    return {
        "roc_auc": float(roc_auc_score(y_test, proba)),
        "f1": float(f1_score(y_test, preds)),
        "precision": float(precision_score(y_test, preds)),
        "recall": float(recall_score(y_test, preds)),
        "accuracy": float(accuracy_score(y_test, preds)),
        "confusion_matrix": confusion_matrix(y_test, preds).tolist(),
        "classification_report": classification_report(y_test, preds, output_dict=True),
    }


def main():
    # Create output directories
    import os
    os.makedirs('models/diabetes_100k', exist_ok=True)
    os.makedirs('artifacts/diabetes_100k', exist_ok=True)
    
    print("=" * 70)
    print("STAGE 0: Load + prepare data")
    print("=" * 70)
    X, y, feature_cols, gender_enc, smoking_enc = load_and_prepare_data()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )
    print(f"Train: {X_train.shape}, Test: {X_test.shape}")

    print("\n" + "=" * 70)
    print("STAGE 1: Screen model zoo (5-fold CV)")
    print("=" * 70)
    screen_results = screen_models(X_train, y_train)

    # Tune top 3 models
    ranked = sorted(screen_results.items(), key=lambda kv: kv[1]["test_roc_auc"], reverse=True)
    top_models = [name for name, _ in ranked[:3]]
    print(f"\nTop 3 models selected for tuning: {top_models}")

    print("\n" + "=" * 70)
    print("STAGE 2: Hyperparameter tuning")
    print("=" * 70)
    tuned = {}
    for name in top_models:
        print(f"\nTuning {name}...")
        best_pipe, best_params, best_cv_score = tune_model(name, X_train, y_train)
        tuned[name] = {"pipe": best_pipe, "params": best_params, "cv_roc_auc": best_cv_score}
        print(f"  Best CV ROC-AUC: {best_cv_score:.4f}")

    print("\n" + "=" * 70)
    print("STAGE 3: Final evaluation on test set")
    print("=" * 70)
    final_results = {}
    for name, info in tuned.items():
        metrics = evaluate_on_test(info["pipe"], X_test, y_test)
        final_results[name] = metrics
        print(f"  {name:20s} Test ROC-AUC={metrics['roc_auc']:.4f}  "
              f"F1={metrics['f1']:.4f}  Recall={metrics['recall']:.4f}")

    best_name = max(final_results, key=lambda n: final_results[n]["roc_auc"])
    print(f"\n>>> Best model: {best_name} (ROC-AUC={final_results[best_name]['roc_auc']:.4f})")

    print("\n" + "=" * 70)
    print("STAGE 4: Probability calibration")
    print("=" * 70)
    calibrated = CalibratedClassifierCV(tuned[best_name]["pipe"], method="isotonic", cv=5)
    calibrated.fit(X_train, y_train)
    calibrated_metrics = evaluate_on_test(calibrated, X_test, y_test)
    print(f"  Calibrated ROC-AUC={calibrated_metrics['roc_auc']:.4f}  "
          f"F1={calibrated_metrics['f1']:.4f}")

    print("\n" + "=" * 70)
    print("STAGE 5: Save artifacts")
    print("=" * 70)
    joblib.dump(calibrated, "models/diabetes_100k/final_model.joblib")
    joblib.dump(tuned[best_name]["pipe"], "models/diabetes_100k/best_pipeline_uncalibrated.joblib")

    metadata = {
        "dataset": "Diabetes 100K",
        "samples_total": len(X),
        "samples_train": len(X_train),
        "samples_test": len(X_test),
        "best_model_name": best_name,
        "features": feature_cols,
        "screen_results": screen_results,
        "tuned_params": {n: tuned[n]["params"] for n in tuned},
        "tuned_cv_roc_auc": {n: tuned[n]["cv_roc_auc"] for n in tuned},
        "test_results_pre_calibration": final_results,
        "test_results_calibrated": calibrated_metrics,
        "feature_stats": {
            "means": X.mean().to_dict(),
            "stds": X.std().to_dict(),
        },
    }
    
    with open("artifacts/diabetes_100k/metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print("\nSaved:")
    print("  models/diabetes_100k/final_model.joblib")
    print("  models/diabetes_100k/best_pipeline_uncalibrated.joblib")
    print("  models/diabetes_100k/gender_encoder.joblib")
    print("  models/diabetes_100k/smoking_encoder.joblib")
    print("  artifacts/diabetes_100k/metadata.json")
    print("\nDone! 🎉")
    print(f"\n100K Dataset Result: ROC-AUC = {calibrated_metrics['roc_auc']:.4f}")
    print("Compare with Pima (~0.807) - likely better due to:")
    print("  • 130x more training data")
    print("  • HbA1c (gold standard diabetes test)")
    print("  • No missing values")


if __name__ == "__main__":
    main()
