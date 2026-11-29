"""
Diabetes Prediction Pro - Dual Dataset Streamlit App
Supports both Pima Indians and 100K datasets
"""

import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Diabetes Prediction Pro", page_icon="🩺", layout="wide")

# Dataset configurations
DATASETS = {
    "Pima Indians (768 samples)": {
        "model_path": "models/final_model.joblib",
        "metadata_path": "artifacts/metadata.json",
        "features": ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
                    'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'],
        "feature_info": {
            "Pregnancies": {"min": 0, "max": 17, "default": 1, "step": 1, "help": "Number of pregnancies"},
            "Glucose": {"min": 40, "max": 250, "default": 117, "step": 1, "help": "Plasma glucose (mg/dL)"},
            "BloodPressure": {"min": 30, "max": 140, "default": 72, "step": 1, "help": "Diastolic BP (mm Hg)"},
            "SkinThickness": {"min": 5, "max": 99, "default": 23, "step": 1, "help": "Triceps skinfold (mm)"},
            "Insulin": {"min": 0, "max": 850, "default": 30, "step": 1, "help": "2-hour serum insulin (mu U/mL)"},
            "BMI": {"min": 12.0, "max": 70.0, "default": 32.0, "step": 0.1, "help": "Body Mass Index"},
            "DiabetesPedigreeFunction": {"min": 0.05, "max": 2.5, "default": 0.37, "step": 0.01, "help": "Genetic diabetes likelihood"},
            "Age": {"min": 18, "max": 100, "default": 33, "step": 1, "help": "Age in years"}
        },
        "type": "pima"
    },
    "Diabetes 100K (100,000 samples)": {
        "model_path": "models/diabetes_100k/final_model.joblib",
        "metadata_path": "artifacts/diabetes_100k/metadata.json",
        "encoders": {
            "gender": "models/diabetes_100k/gender_encoder.joblib",
            "smoking": "models/diabetes_100k/smoking_encoder.joblib"
        },
        "features": ['age', 'gender_encoded', 'bmi', 'hypertension', 'heart_disease', 
                    'smoking_encoded', 'HbA1c_level', 'blood_glucose_level'],
        "feature_info": {
            "age": {"min": 18, "max": 100, "default": 50, "step": 1, "help": "Age in years"},
            "gender": {"options": ["Female", "Male", "Other"], "default": "Female", "help": "Gender"},
            "bmi": {"min": 15.0, "max": 60.0, "default": 27.5, "step": 0.1, "help": "Body Mass Index"},
            "hypertension": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0, "help": "Has hypertension"},
            "heart_disease": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0, "help": "Has heart disease"},
            "smoking_history": {"options": ["never", "No Info", "current", "former", "ever", "not current"], 
                              "default": "never", "help": "Smoking history"},
            "HbA1c_level": {"min": 3.5, "max": 9.0, "default": 5.7, "step": 0.1, "help": "Hemoglobin A1c level (%)"},
            "blood_glucose_level": {"min": 60, "max": 300, "default": 100, "step": 1, "help": "Blood glucose level (mg/dL)"}
        },
        "type": "100k"
    }
}

@st.cache_resource
def load_model_artifacts(dataset_name):
    """Load model and metadata for selected dataset"""
    config = DATASETS[dataset_name]
    model = joblib.load(config["model_path"])
    
    with open(config["metadata_path"]) as f:
        metadata = json.load(f)
    
    encoders = {}
    if "encoders" in config:
        for key, path in config["encoders"].items():
            encoders[key] = joblib.load(path)
    
    return model, metadata, encoders, config


def risk_bucket(p):
    if p < 0.30:
        return "Low", "#2ecc71"
    elif p < 0.60:
        return "Moderate", "#f39c12"
    else:
        return "High", "#e74c3c"


def render_gauge(proba, bucket, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=proba * 100,
        number={"suffix": "%"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": color},
            "steps": [
                {"range": [0, 30], "color": "#eafaf1"},
                {"range": [30, 60], "color": "#fef5e7"},
                {"range": [60, 100], "color": "#fdedec"},
            ],
        },
        title={"text": f"Predicted Diabetes Risk - {bucket}"},
    ))
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=60, b=10))
    return fig


# Sidebar
st.sidebar.title("🩺 Diabetes Prediction Pro")
st.sidebar.markdown("### Multi-Dataset Support")

dataset_choice = st.sidebar.selectbox(
    "Select Dataset",
    list(DATASETS.keys()),
    help="Choose which dataset model to use for predictions"
)

model, metadata, encoders, config = load_model_artifacts(dataset_choice)

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Active Model:** {metadata.get('best_model_name', 'RandomForest')}")
samples = metadata.get('samples', 'N/A')
if isinstance(samples, (int, float)):
    st.sidebar.markdown(f"**Dataset:** {samples:,} samples")
else:
    st.sidebar.markdown(f"**Dataset:** {samples} samples")
if 'test_metrics' in metadata:
    st.sidebar.markdown(f"**ROC-AUC:** {metadata['test_metrics'].get('roc_auc', metadata.get('test_results_calibrated', {}).get('roc_auc', 0)):.4f}")

st.sidebar.markdown("---")
st.sidebar.caption(
    "⚠️ Educational project only. NOT for medical diagnosis. "
    "Consult healthcare professionals for health concerns."
)

# Main tabs
tab1, tab2, tab3 = st.tabs(["🔮 Predict", "📊 Model Info", "📁 Batch Predict"])

# TAB 1: Prediction
with tab1:
    st.header(f"Risk Prediction - {dataset_choice}")
    
    input_dict = {}
    
    if config["type"] == "pima":
        # Pima dataset inputs
        cols = st.columns(4)
        for i, (feat, info) in enumerate(config["feature_info"].items()):
            with cols[i % 4]:
                input_dict[feat] = st.number_input(
                    feat, 
                    min_value=float(info["min"]),
                    max_value=float(info["max"]),
                    value=float(info["default"]),
                    step=float(info["step"]),
                    help=info["help"],
                    key=f"pima_{feat}"
                )
        
        if st.button("Predict Risk", type="primary"):
            X = pd.DataFrame([input_dict])[config["features"]]
            proba = model.predict_proba(X)[0, 1]
            bucket, color = risk_bucket(proba)
            
            c1, c2 = st.columns([1, 2])
            with c1:
                st.plotly_chart(render_gauge(proba, bucket, color), use_container_width=True)
            
            with c2:
                st.subheader("Feature Values")
                for feat, val in input_dict.items():
                    st.metric(feat, f"{val:.1f}")
            
            st.info(
                f"Predicted diabetes probability: **{proba*100:.1f}%** ({bucket} risk). "
                f"Based on Pima Indians dataset with 8 clinical measurements."
            )
    
    else:  # 100K dataset
        # 100K dataset inputs
        cols = st.columns(3)
        
        with cols[0]:
            age = st.number_input("Age", min_value=18, max_value=100, value=50, step=1)
            gender = st.selectbox("Gender", ["Female", "Male", "Other"])
            bmi = st.number_input("BMI", min_value=15.0, max_value=60.0, value=27.5, step=0.1)
        
        with cols[1]:
            hypertension = st.selectbox("Hypertension", ["No", "Yes"])
            heart_disease = st.selectbox("Heart Disease", ["No", "Yes"])
            smoking = st.selectbox("Smoking History", ["never", "No Info", "current", "former", "ever", "not current"])
        
        with cols[2]:
            hba1c = st.number_input("HbA1c Level (%)", min_value=3.5, max_value=9.0, value=5.7, step=0.1,
                                   help="Gold standard diabetes test - normal <5.7%")
            glucose = st.number_input("Blood Glucose (mg/dL)", min_value=60, max_value=300, value=100, step=1)
        
        if st.button("Predict Risk", type="primary", key="predict_100k"):
            # Encode inputs
            gender_encoded = encoders['gender'].transform([gender])[0]
            smoking_encoded = encoders['smoking'].transform([smoking])[0]
            hypertension_val = 1 if hypertension == "Yes" else 0
            heart_disease_val = 1 if heart_disease == "Yes" else 0
            
            # Create feature vector
            X = pd.DataFrame([{
                'age': age,
                'gender_encoded': gender_encoded,
                'bmi': bmi,
                'hypertension': hypertension_val,
                'heart_disease': heart_disease_val,
                'smoking_encoded': smoking_encoded,
                'HbA1c_level': hba1c,
                'blood_glucose_level': glucose
            }])
            
            proba = model.predict_proba(X)[0, 1]
            bucket, color = risk_bucket(proba)
            
            c1, c2 = st.columns([1, 2])
            with c1:
                st.plotly_chart(render_gauge(proba, bucket, color), use_container_width=True)
            
            with c2:
                st.subheader("Your Profile")
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Age", f"{age} years")
                    st.metric("BMI", f"{bmi:.1f}")
                    st.metric("HbA1c", f"{hba1c:.1f}%")
                    st.metric("Glucose", f"{glucose} mg/dL")
                with col2:
                    st.metric("Gender", gender)
                    st.metric("Hypertension", hypertension)
                    st.metric("Heart Disease", heart_disease)
                    st.metric("Smoking", smoking)
            
            # Interpretation
            st.subheader("Clinical Interpretation")
            interpretation = []
            if hba1c >= 6.5:
                interpretation.append("⚠️ **HbA1c ≥6.5%** indicates diabetes diagnosis criteria")
            elif hba1c >= 5.7:
                interpretation.append("⚠️ **HbA1c 5.7-6.4%** suggests prediabetes")
            else:
                interpretation.append("✅ **HbA1c <5.7%** is normal range")
            
            if glucose >= 126:
                interpretation.append("⚠️ **Fasting glucose ≥126 mg/dL** indicates diabetes")
            elif glucose >= 100:
                interpretation.append("⚠️ **Glucose 100-125 mg/dL** suggests prediabetes")
            
            if bmi >= 30:
                interpretation.append("⚠️ **BMI ≥30** indicates obesity (diabetes risk factor)")
            
            st.markdown("\n".join(interpretation))
            
            st.info(
                f"ML Model Prediction: **{proba*100:.1f}%** diabetes probability ({bucket} risk). "
                f"Based on 100,000-sample dataset with modern clinical markers."
            )

# TAB 2: Model Info
with tab2:
    st.header("Model Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Dataset Statistics")
        samples = metadata.get('samples', metadata.get('samples_total', 'N/A'))
        if isinstance(samples, (int, float)):
            st.metric("Total Samples", f"{samples:,}")
        else:
            st.metric("Total Samples", str(samples))
        st.metric("Features", len(metadata.get('features', [])))
        st.metric("Model Type", metadata.get('best_model_name', 'RandomForest'))
    
    with col2:
        st.subheader("Performance Metrics")
        metrics = metadata.get('test_metrics') or metadata.get('test_results_calibrated', {})
        if metrics:
            st.metric("ROC-AUC", f"{metrics.get('roc_auc', 0):.4f}")
            st.metric("Accuracy", f"{metrics.get('accuracy', 0):.4f}")
            st.metric("F1 Score", f"{metrics.get('f1', 0):.4f}")
    
    st.subheader("Features Used")
    features_df = pd.DataFrame({
        'Feature': metadata.get('features', []),
        'Index': range(len(metadata.get('features', [])))
    })
    st.dataframe(features_df, use_container_width=True)
    
    if config["type"] == "100k":
        st.subheader("Feature Encodings")
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Gender Mapping:**")
            st.json(metadata.get('gender_mapping', {}))
        with col2:
            st.write("**Smoking Mapping:**")
            st.json(metadata.get('smoking_mapping', {}))

# TAB 3: Batch Predict
with tab3:
    st.header("Batch Prediction")
    st.markdown(f"Upload a CSV with the required features for {dataset_choice}")
    
    # Show required columns
    st.subheader("Required Columns")
    if config["type"] == "pima":
        st.code(", ".join(config["features"]))
    else:
        st.code("age, gender, bmi, hypertension, heart_disease, smoking_history, HbA1c_level, blood_glucose_level")
    
    # Create template
    if config["type"] == "pima":
        template = pd.DataFrame([{f: config["feature_info"][f]["default"] for f in config["features"]}])
    else:
        template = pd.DataFrame([{
            'age': 50, 'gender': 'Female', 'bmi': 27.5, 'hypertension': 0,
            'heart_disease': 0, 'smoking_history': 'never', 'HbA1c_level': 5.7,
            'blood_glucose_level': 100
        }])
    
    st.download_button(
        "📥 Download CSV Template",
        template.to_csv(index=False),
        file_name=f"template_{config['type']}.csv",
        mime="text/csv"
    )
    
    uploaded = st.file_uploader("Upload CSV", type="csv")
    
    if uploaded:
        try:
            df = pd.read_csv(uploaded)
            st.success(f"Loaded {len(df)} rows")
            
            if st.button("Generate Predictions"):
                if config["type"] == "pima":
                    X = df[config["features"]]
                else:
                    # Encode categorical features
                    df['gender_encoded'] = encoders['gender'].transform(df['gender'])
                    df['smoking_encoded'] = encoders['smoking'].transform(df['smoking_history'])
                    X = df[['age', 'gender_encoded', 'bmi', 'hypertension', 'heart_disease',
                           'smoking_encoded', 'HbA1c_level', 'blood_glucose_level']]
                
                probs = model.predict_proba(X)[:, 1]
                df['Predicted_Risk_%'] = (probs * 100).round(1)
                df['Risk_Category'] = [risk_bucket(p)[0] for p in probs]
                
                st.dataframe(df, use_container_width=True)
                
                st.download_button(
                    "📥 Download Predictions",
                    df.to_csv(index=False),
                    file_name="predictions.csv",
                    mime="text/csv"
                )
                
                # Show distribution
                fig = px.histogram(
                    df, x='Predicted_Risk_%', color='Risk_Category',
                    title="Risk Distribution",
                    color_discrete_map={"Low": "#2ecc71", "Moderate": "#f39c12", "High": "#e74c3c"}
                )
                st.plotly_chart(fig, use_container_width=True)
        
        except Exception as e:
            st.error(f"Error: {e}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Diabetes Prediction Pro | Multi-Dataset ML Pipeline | "
    f"Currently using: {dataset_choice}"
    "</div>",
    unsafe_allow_html=True
)
