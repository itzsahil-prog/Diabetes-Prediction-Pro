"""
Example: Single patient prediction

This script demonstrates how to load the model and make a 
prediction for a single patient.
"""
import joblib
import numpy as np


def predict_single_patient():
    """Make a prediction for a single patient."""
    
    # Load the trained model
    print("Loading model...")
    model = joblib.load('models/final_model.joblib')
    print("✓ Model loaded successfully")
    
    # Example patient data
    # Features: Pregnancies, Glucose, BloodPressure, SkinThickness, 
    #           Insulin, BMI, DiabetesPedigreeFunction, Age
    patient_data = np.array([[6, 148, 72, 35, 0, 33.6, 0.627, 50]])
    
    print("\nPatient Information:")
    print("=" * 50)
    print(f"Pregnancies: {patient_data[0, 0]}")
    print(f"Glucose: {patient_data[0, 1]} mg/dL")
    print(f"Blood Pressure: {patient_data[0, 2]} mm Hg")
    print(f"Skin Thickness: {patient_data[0, 3]} mm")
    print(f"Insulin: {patient_data[0, 4]} μU/mL")
    print(f"BMI: {patient_data[0, 5]}")
    print(f"Diabetes Pedigree Function: {patient_data[0, 6]}")
    print(f"Age: {patient_data[0, 7]} years")
    
    # Make prediction
    prediction = model.predict(patient_data)[0]
    probability = model.predict_proba(patient_data)[0]
    
    print("\nPrediction Results:")
    print("=" * 50)
    print(f"Diabetes Risk: {'HIGH RISK' if prediction == 1 else 'LOW RISK'}")
    print(f"Probability of No Diabetes: {probability[0]:.2%}")
    print(f"Probability of Diabetes: {probability[1]:.2%}")
    
    # Risk assessment
    if probability[1] < 0.3:
        risk_level = "Low"
        recommendation = "Continue regular health check-ups"
    elif probability[1] < 0.7:
        risk_level = "Moderate"
        recommendation = "Consult healthcare provider for assessment"
    else:
        risk_level = "High"
        recommendation = "Seek immediate medical consultation"
    
    print(f"\nRisk Level: {risk_level}")
    print(f"Recommendation: {recommendation}")


if __name__ == "__main__":
    predict_single_patient()
