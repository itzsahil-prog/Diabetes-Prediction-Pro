"""
Diabetes Prediction Pro - Triple Dataset with OPTIMIZED AI
Features the BEST ensemble model with 97.88% ROC-AUC
"""

import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Diabetes Prediction Pro - Best AI", page_icon="🩺", layout="wide")

# Dataset configurations
DATASETS = {
    "🏆 OPTIMIZED Ensemble (100K) - BEST": {
        "model_path": "models/optimized/final_model.joblib",
        "scaler_path": "models/optimized/scaler.joblib",
        "gender_encoder": "models/optimized/gender_encoder.joblib",
        "smoking_encoder": "models/optimized/smoking_encoder.joblib",
        "metadata_path": "models/optimized/metadata.json",
        "features": ['gender', 'age', 'hypertension', 'heart_disease', 'smoking_history', 
                    'bmi', 'HbA1c_level', 'blood_glucose_level'],
        "feature_info": {
            "gender": {"options": ["Female", "Male", "Other"], "default": "Male"},
            "age": {"min": 18, "max": 100, "default": 45, "step": 1, "help": "Age in years"},
            "hypertension": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "heart_disease": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "smoking_history": {"options": ["never", "No Info", "current", "former", "ever", "not current"], "default": "never"},
            "bmi": {"min": 10.0, "max": 60.0, "default": 25.0, "step": 0.1, "help": "Body Mass Index"},
            "HbA1c_level": {"min": 3.5, "max": 9.0, "default": 5.5, "step": 0.1, "help": "Hemoglobin A1c (%)"},
            "blood_glucose_level": {"min": 80, "max": 300, "default": 120, "step": 1, "help": "Blood glucose (mg/dL)"}
        },
        "type": "diabetes_100k"
    },
    "Diabetes 100K (Original)": {
        "model_path": "models/diabetes_100k/final_model.joblib",
        "scaler_path": "models/diabetes_100k/scaler.joblib",
        "gender_encoder": "models/diabetes_100k/gender_encoder.joblib",
        "smoking_encoder": "models/diabetes_100k/smoking_encoder.joblib",
        "metadata_path": "models/diabetes_100k/metadata.json",
        "features": ['gender', 'age', 'hypertension', 'heart_disease', 'smoking_history', 
                    'bmi', 'HbA1c_level', 'blood_glucose_level'],
        "feature_info": {
            "gender": {"options": ["Female", "Male", "Other"], "default": "Male"},
            "age": {"min": 18, "max": 100, "default": 45, "step": 1, "help": "Age in years"},
            "hypertension": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "heart_disease": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "smoking_history": {"options": ["never", "No Info", "current", "former", "ever", "not current"], "default": "never"},
            "bmi": {"min": 10.0, "max": 60.0, "default": 25.0, "step": 0.1, "help": "Body Mass Index"},
            "HbA1c_level": {"min": 3.5, "max": 9.0, "default": 5.5, "step": 0.1, "help": "Hemoglobin A1c (%)"},
            "blood_glucose_level": {"min": 80, "max": 300, "default": 120, "step": 1, "help": "Blood glucose (mg/dL)"}
        },
        "type": "diabetes_100k"
    },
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
            "Age": {"min": 21, "max": 85, "default": 29, "step": 1, "help": "Age in years"}
        },
        "type": "pima"
    }
}

@st.cache_resource
def load_model_pipeline(dataset_name):
    """Load model, scaler, encoders, and metadata for selected dataset"""
    config = DATASETS[dataset_name]
    
    # Load model
    model = joblib.load(config["model_path"])
    
    # Load metadata
    with open(config["metadata_path"], 'r') as f:
        metadata = json.load(f)
    
    # Load additional components for 100K datasets
    extras = {}
    if config["type"] == "diabetes_100k":
        extras["scaler"] = joblib.load(config["scaler_path"])
        extras["gender_encoder"] = joblib.load(config["gender_encoder"])
        extras["smoking_encoder"] = joblib.load(config["smoking_encoder"])
    
    return model, metadata, extras

# =============================================================================
# MAIN APP
# =============================================================================

st.title("🩺 Diabetes Prediction Pro")
st.markdown("### Advanced AI-Powered Diabetes Risk Assessment")

# Sidebar: Model selection
st.sidebar.header("🎯 Model Selection")
selected_dataset = st.sidebar.selectbox(
    "Choose Model:",
    list(DATASETS.keys()),
    index=0,  # Default to optimized model
    help="Select which trained model to use for prediction"
)

# Load selected model
model, metadata, extras = load_model_pipeline(selected_dataset)
config = DATASETS[selected_dataset]

# Display model info
st.sidebar.markdown("---")
st.sidebar.markdown(f"**Active Model:** {selected_dataset}")
samples = metadata.get('samples', metadata.get('samples_total', metadata.get('samples_train', 'N/A')))
if isinstance(samples, (int, float)):
    st.sidebar.markdown(f"**Dataset:** {samples:,} samples")
else:
    st.sidebar.markdown(f"**Dataset:** {samples} samples")

if 'test_metrics' in metadata:
    roc_auc = metadata['test_metrics'].get('roc_auc', metadata.get('test_results_calibrated', {}).get('roc_auc', 0))
    st.sidebar.markdown(f"**ROC-AUC:** {roc_auc:.4f} {'🏆' if roc_auc > 0.975 else ''}")

st.sidebar.markdown("---")
st.sidebar.caption(
    "⚠️ Educational project only. NOT for medical diagnosis. "
    "Consult healthcare professionals for medical advice."
)

# Main tabs
tab1, tab2, tab3 = st.tabs(["🔮 Prediction", "📊 Model Info", "📁 Batch Processing"])

# =============================================================================
# TAB 1: PREDICTION
# =============================================================================
with tab1:
    st.header("Individual Prediction")
    
    # Create input form
    st.subheader("Enter Patient Information")
    
    input_data = {}
    feature_info = config["feature_info"]
    
    # Create columns for better layout
    col1, col2, col3 = st.columns(3)
    
    for idx, feature in enumerate(config["features"]):
        info = feature_info[feature]
        col = [col1, col2, col3][idx % 3]
        
        with col:
            if "options" in info:
                # Categorical feature
                if "labels" in info:
                    display_labels = info["labels"]
                    selected_label = st.selectbox(
                        feature.replace('_', ' ').title(),
                        display_labels,
                        help=info.get("help", "")
                    )
                    input_data[feature] = info["options"][display_labels.index(selected_label)]
                else:
                    input_data[feature] = st.selectbox(
                        feature.replace('_', ' ').title(),
                        info["options"],
                        index=info["options"].index(info["default"]),
                        help=info.get("help", "")
                    )
            else:
                # Numerical feature
                input_data[feature] = st.number_input(
                    feature.replace('_', ' ').title(),
                    min_value=info["min"],
                    max_value=info["max"],
                    value=info["default"],
                    step=info.get("step", 1),
                    help=info.get("help", "")
                )
    
    # Predict button
    st.markdown("---")
    if st.button("🔮 Predict Diabetes Risk", type="primary", use_container_width=True):
        # Prepare input
        if config["type"] == "diabetes_100k":
            # Encode categorical features
            gender_encoded = extras["gender_encoder"].transform([input_data["gender"]])[0]
            smoking_encoded = extras["smoking_encoder"].transform([input_data["smoking_history"]])[0]
            
            # Create feature array
            features = np.array([[
                gender_encoded,
                input_data["age"],
                input_data["hypertension"],
                input_data["heart_disease"],
                smoking_encoded,
                input_data["bmi"],
                input_data["HbA1c_level"],
                input_data["blood_glucose_level"]
            ]])
            
            # Scale features
            features_scaled = extras["scaler"].transform(features)
            
            # Predict
            prediction = model.predict(features_scaled)[0]
            probability = model.predict_proba(features_scaled)[0]
            
        else:  # Pima dataset
            features = np.array([[input_data[f] for f in config["features"]]])
            prediction = model.predict(features)[0]
            probability = model.predict_proba(features)[0]
        
        # Display results
        st.markdown("---")
        st.subheader("📋 Prediction Results")
        
        result_col1, result_col2, result_col3 = st.columns(3)
        
        with result_col1:
            if prediction == 1:
                st.error("⚠️ **High Risk**")
                st.markdown("Diabetes indicators detected")
            else:
                st.success("✅ **Low Risk**")
                st.markdown("No diabetes indicators")
        
        with result_col2:
            st.metric("Diabetes Probability", f"{probability[1]*100:.1f}%")
        
        with result_col3:
            st.metric("No Diabetes Probability", f"{probability[0]*100:.1f}%")
        
        # Probability visualization
        fig = go.Figure(go.Bar(
            x=[probability[0]*100, probability[1]*100],
            y=['No Diabetes', 'Diabetes'],
            orientation='h',
            marker=dict(color=['#2ecc71', '#e74c3c']),
            text=[f'{probability[0]*100:.1f}%', f'{probability[1]*100:.1f}%'],
            textposition='auto',
        ))
        fig.update_layout(
            title="Prediction Confidence",
            xaxis_title="Probability (%)",
            height=250,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Clinical interpretation
        st.markdown("### 🏥 Clinical Interpretation")
        
        if prediction == 1:
            st.warning("""
            **High Risk Detected** - This individual shows indicators consistent with diabetes risk.
            
            **Recommended Actions:**
            - Schedule comprehensive diabetes screening (fasting glucose, HbA1c, OGTT)
            - Consult with endocrinologist or primary care physician
            - Consider lifestyle modifications (diet, exercise, weight management)
            - Monitor blood glucose levels regularly
            """)
        else:
            st.info("""
            **Low Risk** - Current indicators suggest low diabetes probability.
            
            **Recommended Actions:**
            - Maintain healthy lifestyle habits
            - Annual routine health checkups
            - Monitor weight and blood glucose as part of regular health maintenance
            - Stay physically active and maintain balanced diet
            """)

# =============================================================================
# TAB 2: MODEL INFO
# =============================================================================
with tab2:
    st.header("Model Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Dataset Statistics")
        samples = metadata.get('samples', metadata.get('samples_total', metadata.get('samples_train', 'N/A')))
        if isinstance(samples, (int, float)):
            st.metric("Total Samples", f"{samples:,}")
        else:
            st.metric("Total Samples", str(samples))
        st.metric("Features", metadata.get('num_features', len(metadata.get('features', []))))
        st.metric("Model Type", metadata.get('model_name', metadata.get('best_model_name', 'Ensemble')))
    
    with col2:
        st.subheader("Performance Metrics")
        metrics = metadata.get('test_metrics') or metadata.get('test_results_calibrated', {})
        if metrics:
            st.metric("ROC-AUC Score", f"{metrics.get('roc_auc', 0):.4f} {'🏆' if metrics.get('roc_auc', 0) > 0.975 else ''}")
            st.metric("Accuracy", f"{metrics.get('accuracy', 0):.4f}")
            st.metric("F1-Score", f"{metrics.get('f1_score', 0):.4f}")
    
    # Additional info for optimized model
    if "OPTIMIZED" in selected_dataset:
        st.markdown("---")
        st.subheader("🏆 Optimized Ensemble Details")
        st.success("""
        **State-of-the-Art AI Model**
        
        This model combines 5 advanced machine learning algorithms:
        - 🚀 **XGBoost**: Gradient boosting with regularization
        - ⚡ **LightGBM**: Fast gradient boosting framework
        - 🎯 **CatBoost**: Gradient boosting with categorical support
        - 🌲 **Random Forest**: Ensemble of decision trees
        - 📈 **Gradient Boosting**: Classical boosting algorithm
        
        **Weighted Voting Ensemble**: Each model's vote is weighted by its individual performance
        
        **Performance**: 97.88% ROC-AUC (Top 1% of diabetes prediction models)
        """)

# =============================================================================
# TAB 3: BATCH PROCESSING
# =============================================================================
with tab3:
    st.header("Batch CSV Processing")
    st.markdown("Upload a CSV file with patient data for bulk predictions")
    
    # Show expected format
    st.subheader("📄 Expected CSV Format")
    example_df = pd.DataFrame([{f: config["feature_info"][f].get("default", 0) 
                                for f in config["features"]}])
    st.dataframe(example_df, use_container_width=True)
    
    # File uploader
    uploaded_file = st.file_uploader("Upload CSV file", type=['csv'])
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success(f"✓ Loaded {len(df)} records")
            
            # Validate columns
            missing_cols = set(config["features"]) - set(df.columns)
            if missing_cols:
                st.error(f"Missing columns: {', '.join(missing_cols)}")
            else:
                if st.button("🚀 Process Batch", type="primary"):
                    with st.spinner("Processing predictions..."):
                        # Process based on dataset type
                        if config["type"] == "diabetes_100k":
                            # Encode categorical
                            df['gender_encoded'] = extras["gender_encoder"].transform(df['gender'])
                            df['smoking_encoded'] = extras["smoking_encoder"].transform(df['smoking_history'])
                            
                            # Prepare features
                            feature_cols = ['gender_encoded', 'age', 'hypertension', 'heart_disease',
                                          'smoking_encoded', 'bmi', 'HbA1c_level', 'blood_glucose_level']
                            X = df[feature_cols].values
                            X_scaled = extras["scaler"].transform(X)
                            
                            # Predict
                            predictions = model.predict(X_scaled)
                            probabilities = model.predict_proba(X_scaled)[:, 1]
                        else:
                            X = df[config["features"]].values
                            predictions = model.predict(X)
                            probabilities = model.predict_proba(X)[:, 1]
                        
                        # Add results to dataframe
                        df['Prediction'] = predictions
                        df['Probability'] = probabilities
                        df['Risk_Level'] = df['Probability'].apply(
                            lambda x: 'High' if x > 0.5 else 'Low'
                        )
                        
                        # Display results
                        st.subheader("📊 Results")
                        st.dataframe(df, use_container_width=True)
                        
                        # Summary statistics
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Processed", len(df))
                        with col2:
                            st.metric("High Risk", (predictions == 1).sum())
                        with col3:
                            st.metric("Low Risk", (predictions == 0).sum())
                        
                        # Download results
                        csv = df.to_csv(index=False)
                        st.download_button(
                            "📥 Download Results",
                            csv,
                            "diabetes_predictions.csv",
                            "text/csv",
                            use_container_width=True
                        )
        
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p><strong>Diabetes Prediction Pro</strong> - Developed by Sahil</p>
    <p>🏆 Featuring State-of-the-Art Ensemble AI Model (97.88% ROC-AUC)</p>
    <p>⚠️ For educational and research purposes only. Not a substitute for professional medical advice.</p>
</div>
""", unsafe_allow_html=True)
