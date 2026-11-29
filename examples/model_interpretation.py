"""
Example: Model interpretation with SHAP

This script demonstrates how to interpret model predictions
using SHAP values.
"""
import joblib
import numpy as np
import shap
import matplotlib.pyplot as plt


def interpret_prediction():
    """Interpret a single prediction using SHAP."""
    
    print("Loading model and explainer...")
    model = joblib.load('models/final_model.joblib')
    
    try:
        explainer = joblib.load('artifacts/shap_explainer.joblib')
        print("✓ Loaded cached explainer")
    except:
        print("Creating new explainer (this may take a moment)...")
        import pandas as pd
        data = pd.read_csv('data/diabetes_clean.csv')
        X = data.drop('Outcome', axis=1)
        explainer = shap.TreeExplainer(model.named_steps['classifier'])
        print("✓ Explainer created")
    
    # Example patient
    patient_data = np.array([[6, 148, 72, 35, 0, 33.6, 0.627, 50]])
    feature_names = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
                     'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
    
    # Transform data (scaling)
    patient_scaled = model.named_steps['scaler'].transform(patient_data)
    
    # Get SHAP values
    shap_values = explainer.shap_values(patient_scaled)
    
    # If binary classification returns list, take positive class
    if isinstance(shap_values, list):
        shap_values = shap_values[1]
    
    print("\nFeature Contributions (SHAP values):")
    print("=" * 60)
    
    # Sort by absolute SHAP value
    shap_abs = np.abs(shap_values[0])
    sorted_idx = np.argsort(shap_abs)[::-1]
    
    for idx in sorted_idx:
        feature = feature_names[idx]
        value = patient_data[0, idx]
        contribution = shap_values[0, idx]
        direction = "increases" if contribution > 0 else "decreases"
        print(f"{feature:25s} = {value:6.2f}  |  {direction} risk by {abs(contribution):.4f}")
    
    print("\nInterpretation:")
    print("=" * 60)
    prediction = model.predict(patient_data)[0]
    probability = model.predict_proba(patient_data)[0, 1]
    
    print(f"Prediction: {'Diabetic' if prediction == 1 else 'Non-Diabetic'}")
    print(f"Risk Probability: {probability:.2%}")
    print(f"\nTop 3 risk-increasing factors:")
    
    positive_contributions = [(feature_names[i], shap_values[0, i], patient_data[0, i]) 
                               for i in range(len(feature_names)) if shap_values[0, i] > 0]
    positive_contributions.sort(key=lambda x: x[1], reverse=True)
    
    for i, (feature, contrib, value) in enumerate(positive_contributions[:3], 1):
        print(f"  {i}. {feature}: {value:.2f} (contribution: +{contrib:.4f})")


if __name__ == "__main__":
    interpret_prediction()
