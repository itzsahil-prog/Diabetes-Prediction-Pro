# API Documentation

## Model API

### Loading Models

```python
import joblib

# Load model
model = joblib.load('models/diabetes_100k/final_model.joblib')

# Load preprocessing components
scaler = joblib.load('models/diabetes_100k/scaler.joblib')
gender_encoder = joblib.load('models/diabetes_100k/gender_encoder.joblib')
smoking_encoder = joblib.load('models/diabetes_100k/smoking_encoder.joblib')
```

### Making Predictions

```python
import numpy as np

# Prepare input data
patient_data = {
    'gender': 'Male',
    'age': 45,
    'hypertension': 0,
    'heart_disease': 0,
    'smoking_history': 'never',
    'bmi': 28.5,
    'HbA1c_level': 6.2,
    'blood_glucose_level': 140
}

# Encode categorical features
gender_encoded = gender_encoder.transform([patient_data['gender']])[0]
smoking_encoded = smoking_encoder.transform([patient_data['smoking_history']])[0]

# Create feature array
features = np.array([[
    gender_encoded,
    patient_data['age'],
    patient_data['hypertension'],
    patient_data['heart_disease'],
    smoking_encoded,
    patient_data['bmi'],
    patient_data['HbA1c_level'],
    patient_data['blood_glucose_level']
]])

# Scale features
features_scaled = scaler.transform(features)

# Make prediction
prediction = model.predict(features_scaled)[0]  # 0 or 1
probability = model.predict_proba(features_scaled)[0]  # [prob_no_diabetes, prob_diabetes]

print(f"Prediction: {prediction}")
print(f"Probability: {probability[1]:.2%}")
```

## Input Features

### Diabetes 100K Model

| Feature | Type | Range | Description |
|---------|------|-------|-------------|
| gender | str | Female, Male, Other | Biological sex |
| age | int | 18-100 | Age in years |
| hypertension | int | 0, 1 | 0=No, 1=Yes |
| heart_disease | int | 0, 1 | 0=No, 1=Yes |
| smoking_history | str | never, No Info, current, former, ever, not current | Smoking status |
| bmi | float | 10.0-60.0 | Body Mass Index (kg/m²) |
| HbA1c_level | float | 3.5-9.0 | Glycated Hemoglobin (%) |
| blood_glucose_level | int | 80-300 | Fasting glucose (mg/dL) |

### Pima Indians Model

| Feature | Type | Range | Description |
|---------|------|-------|-------------|
| Pregnancies | int | 0-17 | Number of pregnancies |
| Glucose | int | 40-250 | Plasma glucose (mg/dL) |
| BloodPressure | int | 30-140 | Diastolic BP (mm Hg) |
| SkinThickness | int | 5-99 | Triceps skinfold (mm) |
| Insulin | int | 0-850 | 2-hour serum insulin (mu U/mL) |
| BMI | float | 12.0-70.0 | Body Mass Index |
| DiabetesPedigreeFunction | float | 0.05-2.5 | Genetic likelihood |
| Age | int | 21-85 | Age in years |

## Output Format

### Prediction Result

```python
{
    'prediction': 1,  # 0 = No Diabetes, 1 = Diabetes
    'probability': 0.73,  # Probability of diabetes (0.0-1.0)
    'risk_category': 'HIGH'  # LOW, MODERATE, or HIGH
}
```

## Batch Predictions

```python
import pandas as pd

# Load batch data
df = pd.read_csv('patients.csv')

# Encode and scale
df['gender_encoded'] = gender_encoder.transform(df['gender'])
df['smoking_encoded'] = smoking_encoder.transform(df['smoking_history'])

feature_cols = ['gender_encoded', 'age', 'hypertension', 'heart_disease',
                'smoking_encoded', 'bmi', 'HbA1c_level', 'blood_glucose_level']
X = df[feature_cols].values
X_scaled = scaler.transform(X)

# Predict
predictions = model.predict(X_scaled)
probabilities = model.predict_proba(X_scaled)[:, 1]

# Add results
df['prediction'] = predictions
df['probability'] = probabilities
```

## Error Handling

```python
try:
    # Make prediction
    result = model.predict(features_scaled)
except ValueError as e:
    print(f"Invalid input: {e}")
except Exception as e:
    print(f"Prediction error: {e}")
```

## Best Practices

1. **Always validate input ranges**
2. **Handle missing data appropriately**
3. **Use correct encoders for categorical features**
4. **Scale features before prediction**
5. **Never use for clinical diagnosis**

## Model Metadata

Access model information:

```python
import json

with open('models/diabetes_100k/metadata.json', 'r') as f:
    metadata = json.load(f)

print(f"Model: {metadata['model_name']}")
print(f"ROC-AUC: {metadata['test_metrics']['roc_auc']:.4f}")
print(f"Samples: {metadata['samples_total']:,}")
```

## REST API (Future)

Coming soon: RESTful API with FastAPI/Flask for remote predictions.

```python
# Example API endpoint (not yet implemented)
POST /api/v1/predict
{
  "gender": "Male",
  "age": 45,
  ...
}

Response:
{
  "prediction": 1,
  "probability": 0.73,
  "risk_category": "HIGH"
}
```
