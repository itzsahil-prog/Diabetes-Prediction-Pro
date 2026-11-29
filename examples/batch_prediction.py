"""
Example: Batch prediction

This script demonstrates how to make predictions for multiple
patients at once.
"""
import joblib
import numpy as np
import pandas as pd


def predict_batch():
    """Make predictions for multiple patients."""
    
    # Load the trained model
    print("Loading model...")
    model = joblib.load('models/final_model.joblib')
    print("✓ Model loaded successfully\n")
    
    # Example batch data (5 patients)
    batch_data = np.array([
        [6, 148, 72, 35, 0, 33.6, 0.627, 50],  # Patient 1
        [1, 85, 66, 29, 0, 26.6, 0.351, 31],   # Patient 2
        [8, 183, 64, 0, 0, 23.3, 0.672, 32],   # Patient 3
        [1, 89, 66, 23, 94, 28.1, 0.167, 21],  # Patient 4
        [0, 137, 40, 35, 168, 43.1, 2.288, 33] # Patient 5
    ])
    
    # Make predictions
    predictions = model.predict(batch_data)
    probabilities = model.predict_proba(batch_data)
    
    # Create results DataFrame
    results = pd.DataFrame({
        'Patient_ID': [f'P{i+1:03d}' for i in range(len(batch_data))],
        'Pregnancies': batch_data[:, 0],
        'Glucose': batch_data[:, 1],
        'Blood_Pressure': batch_data[:, 2],
        'BMI': batch_data[:, 5],
        'Age': batch_data[:, 7],
        'Prediction': ['Diabetic' if p == 1 else 'Non-Diabetic' for p in predictions],
        'Risk_Probability': probabilities[:, 1],
        'Risk_Level': ['High' if p > 0.7 else 'Moderate' if p > 0.3 else 'Low' 
                       for p in probabilities[:, 1]]
    })
    
    print("Batch Prediction Results:")
    print("=" * 80)
    print(results.to_string(index=False))
    
    # Summary statistics
    print("\n\nSummary:")
    print("=" * 80)
    print(f"Total patients: {len(batch_data)}")
    print(f"Predicted diabetic: {(predictions == 1).sum()}")
    print(f"Predicted non-diabetic: {(predictions == 0).sum()}")
    print(f"Average risk probability: {probabilities[:, 1].mean():.2%}")
    print(f"High risk patients (>70%): {(probabilities[:, 1] > 0.7).sum()}")
    print(f"Moderate risk patients (30-70%): {((probabilities[:, 1] > 0.3) & (probabilities[:, 1] <= 0.7)).sum()}")
    print(f"Low risk patients (<30%): {(probabilities[:, 1] <= 0.3).sum()}")
    
    # Save results
    output_file = 'batch_predictions.csv'
    results.to_csv(output_file, index=False)
    print(f"\n✓ Results saved to {output_file}")


if __name__ == "__main__":
    predict_batch()
