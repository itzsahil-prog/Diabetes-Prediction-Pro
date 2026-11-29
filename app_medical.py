"""
DiabetesCare AI - Clinical Decision Support System
Professional Medical Interface for Diabetes Risk Assessment
"""

import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="DiabetesCare AI - Clinical Portal",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CUSTOM CSS - MEDICAL THEME
# =============================================================================
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-blue: #0066cc;
        --secondary-blue: #004d99;
        --success-green: #28a745;
        --warning-orange: #ff6b35;
        --danger-red: #dc3545;
        --light-gray: #f8f9fa;
        --medium-gray: #e9ecef;
    }
    
    /* Header styling */
    .medical-header {
        background: linear-gradient(135deg, #0066cc 0%, #004d99 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .medical-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    
    .medical-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.95;
    }
    
    /* Professional cards */
    .medical-card {
        background: white;
        border: 2px solid #e9ecef;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .medical-card h3 {
        color: #0066cc;
        margin-top: 0;
        font-weight: 600;
        border-bottom: 2px solid #e9ecef;
        padding-bottom: 0.5rem;
    }
    
    /* Alert boxes */
    .clinical-alert {
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        border-left: 4px solid;
    }
    
    .clinical-alert.high-risk {
        background-color: #fff5f5;
        border-left-color: #dc3545;
        color: #721c24;
    }
    
    .clinical-alert.low-risk {
        background-color: #f0f9ff;
        border-left-color: #28a745;
        color: #155724;
    }
    
    .clinical-alert.warning {
        background-color: #fff8e6;
        border-left-color: #ff6b35;
        color: #856404;
    }
    
    /* Professional metrics */
    .clinical-metric {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        border: 2px solid #e9ecef;
        border-radius: 8px;
        padding: 1.5rem;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .clinical-metric h3 {
        color: #495057;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .clinical-metric .value {
        color: #0066cc;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0.5rem 0;
    }
    
    .clinical-metric .unit {
        color: #6c757d;
        font-size: 0.9rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0066cc 0%, #004d99 100%);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        transform: translateY(-2px);
    }
    
    /* Professional divider */
    .medical-divider {
        border: none;
        height: 2px;
        background: linear-gradient(to right, transparent, #0066cc, transparent);
        margin: 2rem 0;
    }
    
    /* Footer */
    .medical-footer {
        background-color: #f8f9fa;
        border-top: 3px solid #0066cc;
        padding: 2rem;
        margin-top: 3rem;
        text-align: center;
        color: #495057;
    }
    
    /* Professional input fields */
    .stNumberInput, .stSelectbox {
        background-color: white;
        border-radius: 8px;
    }
    
    /* Risk indicator badge */
    .risk-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 1.1rem;
        margin: 1rem 0;
    }
    
    .risk-badge.high {
        background-color: #dc3545;
        color: white;
    }
    
    .risk-badge.low {
        background-color: #28a745;
        color: white;
    }
    
    .risk-badge.moderate {
        background-color: #ff6b35;
        color: white;
    }
    
    /* Professional tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
        background-color: #f8f9fa;
        border-radius: 8px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: white;
        border-radius: 6px;
        font-weight: 600;
        padding: 1rem 2rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #0066cc 0%, #004d99 100%);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# MODEL CONFIGURATIONS
# =============================================================================
DATASETS = {
    "Standard Clinical Model": {
        "model_path": "models/diabetes_100k/final_model.joblib",
        "scaler_path": "models/diabetes_100k/scaler.joblib",
        "gender_encoder": "models/diabetes_100k/gender_encoder.joblib",
        "smoking_encoder": "models/diabetes_100k/smoking_encoder.joblib",
        "metadata_path": "models/diabetes_100k/metadata.json",
        "features": ['gender', 'age', 'hypertension', 'heart_disease', 'smoking_history', 
                    'bmi', 'HbA1c_level', 'blood_glucose_level'],
        "feature_info": {
            "gender": {"options": ["Female", "Male", "Other"], "default": "Male"},
            "age": {"min": 18, "max": 100, "default": 45, "step": 1, "help": "Patient age in years"},
            "hypertension": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "heart_disease": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "smoking_history": {"options": ["never", "No Info", "current", "former", "ever", "not current"], "default": "never"},
            "bmi": {"min": 10.0, "max": 60.0, "default": 25.0, "step": 0.1, "help": "Body Mass Index (kg/m²)"},
            "HbA1c_level": {"min": 3.5, "max": 9.0, "default": 5.5, "step": 0.1, "help": "Glycated Hemoglobin (%)"},
            "blood_glucose_level": {"min": 80, "max": 300, "default": 120, "step": 1, "help": "Fasting Blood Glucose (mg/dL)"}
        },
        "type": "diabetes_100k"
    },
    "Advanced AI Ensemble (Train Locally)": {
        "model_path": "models/optimized/final_model.joblib",
        "scaler_path": "models/optimized/scaler.joblib",
        "gender_encoder": "models/optimized/gender_encoder.joblib",
        "smoking_encoder": "models/optimized/smoking_encoder.joblib",
        "metadata_path": "models/optimized/metadata.json",
        "features": ['gender', 'age', 'hypertension', 'heart_disease', 'smoking_history', 
                    'bmi', 'HbA1c_level', 'blood_glucose_level'],
        "feature_info": {
            "gender": {"options": ["Female", "Male", "Other"], "default": "Male"},
            "age": {"min": 18, "max": 100, "default": 45, "step": 1, "help": "Patient age in years"},
            "hypertension": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "heart_disease": {"options": [0, 1], "labels": ["No", "Yes"], "default": 0},
            "smoking_history": {"options": ["never", "No Info", "current", "former", "ever", "not current"], "default": "never"},
            "bmi": {"min": 10.0, "max": 60.0, "default": 25.0, "step": 0.1, "help": "Body Mass Index (kg/m²)"},
            "HbA1c_level": {"min": 3.5, "max": 9.0, "default": 5.5, "step": 0.1, "help": "Glycated Hemoglobin (%)"},
            "blood_glucose_level": {"min": 80, "max": 300, "default": 120, "step": 1, "help": "Fasting Blood Glucose (mg/dL)"}
        },
        "type": "diabetes_100k"
    }
}

@st.cache_resource
def load_model_pipeline(dataset_name):
    """Load model, scaler, encoders, and metadata"""
    config = DATASETS[dataset_name]
    
    # Try to load the model, fall back to Standard model if optimized not available
    try:
        model = joblib.load(config["model_path"])
    except FileNotFoundError:
        if "Advanced AI Ensemble" in dataset_name:
            st.warning("⚠️ Optimized model not available. Using Standard Clinical Model instead. Train locally with: `python train_optimized_model.py`")
            # Fall back to Standard model
            config = DATASETS["Standard Clinical Model"]
            model = joblib.load(config["model_path"])
        else:
            raise
    
    with open(config["metadata_path"], 'r') as f:
        metadata = json.load(f)
    extras = {
        "scaler": joblib.load(config["scaler_path"]),
        "gender_encoder": joblib.load(config["gender_encoder"]),
        "smoking_encoder": joblib.load(config["smoking_encoder"])
    }
    return model, metadata, extras

# =============================================================================
# HEADER
# =============================================================================
st.markdown("""
<div class="medical-header">
    <h1>🏥 DiabetesCare AI</h1>
    <p>Clinical Decision Support System | Advanced Diabetes Risk Assessment</p>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# SIDEBAR - CLINICAL SETTINGS
# =============================================================================
st.sidebar.markdown("### ⚙️ Clinical Settings")
st.sidebar.markdown("---")

selected_dataset = st.sidebar.selectbox(
    "🔬 Analysis Model:",
    list(DATASETS.keys()),
    index=0,
    help="Select the AI model for risk assessment"
)

model, metadata, extras = load_model_pipeline(selected_dataset)
config = DATASETS[selected_dataset]

# Model info in sidebar
st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Model Information")
samples = metadata.get('samples_total', metadata.get('samples_train', 'N/A'))
if isinstance(samples, (int, float)):
    st.sidebar.info(f"**Training Dataset:** {samples:,} patients")
else:
    st.sidebar.info(f"**Training Dataset:** {samples} patients")

roc_auc = metadata['test_metrics'].get('roc_auc', 0)
st.sidebar.success(f"**Model Accuracy:** {roc_auc*100:.2f}%")

st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ Clinical Information")
st.sidebar.caption("""
**Purpose**: Clinical decision support tool for diabetes risk stratification.

**Intended Use**: Healthcare professionals for preliminary risk assessment.

**Limitations**: Not a replacement for laboratory diagnostics or clinical judgment.
""")

st.sidebar.markdown("---")
st.sidebar.error("""
⚠️ **Medical Disclaimer**

This AI system is for educational and research purposes only. Always confirm with:
- Laboratory tests (HbA1c, FPG, OGTT)
- Clinical examination
- Physician consultation
""")

# =============================================================================
# MAIN CONTENT - TABS
# =============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Patient Assessment", 
    "📈 Clinical Analytics", 
    "📋 Batch Screening",
    "📚 Clinical Guidelines"
])

# =============================================================================
# TAB 1: PATIENT ASSESSMENT
# =============================================================================
with tab1:
    st.markdown("## Patient Risk Assessment")
    
    # Patient ID and Date
    col_id1, col_id2 = st.columns([2, 1])
    with col_id1:
        patient_id = st.text_input("📝 Patient ID / MRN", value="", placeholder="Enter patient identifier")
    with col_id2:
        assessment_date = st.date_input("📅 Assessment Date", value=datetime.now())
    
    st.markdown('<hr class="medical-divider">', unsafe_allow_html=True)
    
    # Clinical Parameters
    st.markdown("### 🩺 Clinical Parameters")
    
    input_data = {}
    feature_info = config["feature_info"]
    
    # Organized clinical sections
    st.markdown("#### Demographics")
    col1, col2 = st.columns(2)
    with col1:
        input_data['gender'] = st.selectbox(
            "Gender",
            feature_info['gender']['options'],
            help="Biological sex"
        )
    with col2:
        input_data['age'] = st.number_input(
            "Age (years)",
            min_value=feature_info['age']['min'],
            max_value=feature_info['age']['max'],
            value=feature_info['age']['default'],
            step=1
        )
    
    st.markdown("#### Medical History")
    col1, col2 = st.columns(2)
    with col1:
        hyp_idx = st.selectbox(
            "Hypertension",
            feature_info['hypertension']['labels'],
            help="History of high blood pressure"
        )
        input_data['hypertension'] = feature_info['hypertension']['options'][
            feature_info['hypertension']['labels'].index(hyp_idx)
        ]
    with col2:
        hd_idx = st.selectbox(
            "Heart Disease",
            feature_info['heart_disease']['labels'],
            help="History of cardiac conditions"
        )
        input_data['heart_disease'] = feature_info['heart_disease']['options'][
            feature_info['heart_disease']['labels'].index(hd_idx)
        ]
    
    input_data['smoking_history'] = st.selectbox(
        "Smoking History",
        feature_info['smoking_history']['options'],
        help="Patient's smoking status"
    )
    
    st.markdown("#### Anthropometric & Laboratory Values")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        input_data['bmi'] = st.number_input(
            "BMI (kg/m²)",
            min_value=feature_info['bmi']['min'],
            max_value=feature_info['bmi']['max'],
            value=feature_info['bmi']['default'],
            step=0.1,
            help="Body Mass Index"
        )
        # BMI interpretation
        bmi_val = input_data['bmi']
        if bmi_val < 18.5:
            st.caption("🔵 Underweight")
        elif bmi_val < 25:
            st.caption("🟢 Normal weight")
        elif bmi_val < 30:
            st.caption("🟡 Overweight")
        else:
            st.caption("🔴 Obese")
    
    with col2:
        input_data['HbA1c_level'] = st.number_input(
            "HbA1c (%)",
            min_value=feature_info['HbA1c_level']['min'],
            max_value=feature_info['HbA1c_level']['max'],
            value=feature_info['HbA1c_level']['default'],
            step=0.1,
            help="Glycated Hemoglobin - 3 month glucose average"
        )
        # HbA1c interpretation
        hba1c_val = input_data['HbA1c_level']
        if hba1c_val < 5.7:
            st.caption("🟢 Normal (<5.7%)")
        elif hba1c_val < 6.5:
            st.caption("🟡 Prediabetes (5.7-6.4%)")
        else:
            st.caption("🔴 Diabetes (≥6.5%)")
    
    with col3:
        input_data['blood_glucose_level'] = st.number_input(
            "Fasting Glucose (mg/dL)",
            min_value=feature_info['blood_glucose_level']['min'],
            max_value=feature_info['blood_glucose_level']['max'],
            value=feature_info['blood_glucose_level']['default'],
            step=1,
            help="Fasting blood glucose level"
        )
        # Glucose interpretation
        glucose_val = input_data['blood_glucose_level']
        if glucose_val < 100:
            st.caption("🟢 Normal (<100)")
        elif glucose_val < 126:
            st.caption("🟡 Prediabetes (100-125)")
        else:
            st.caption("🔴 Diabetes (≥126)")
    
    st.markdown('<hr class="medical-divider">', unsafe_allow_html=True)
    
    # Analyze button
    analyze_col1, analyze_col2, analyze_col3 = st.columns([1, 2, 1])
    with analyze_col2:
        analyze_button = st.button("🔬 Perform Risk Analysis", use_container_width=True, type="primary")
    
    if analyze_button:
        # Encode and prepare input
        gender_encoded = extras["gender_encoder"].transform([input_data["gender"]])[0]
        smoking_encoded = extras["smoking_encoder"].transform([input_data["smoking_history"]])[0]
        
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
        
        features_scaled = extras["scaler"].transform(features)
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0]
        
        st.markdown('<hr class="medical-divider">', unsafe_allow_html=True)
        
        # Results header
        st.markdown("## 📊 Clinical Assessment Results")
        
        if patient_id:
            st.markdown(f"**Patient ID:** {patient_id} | **Date:** {assessment_date}")
        
        # Risk classification
        risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
        risk_color = "high" if prediction == 1 else "low"
        confidence = probability[1] * 100
        
        st.markdown(f"""
        <div class="clinical-alert {'high-risk' if prediction == 1 else 'low-risk'}">
            <h2 style="margin:0;">{'⚠️ HIGH RISK' if prediction == 1 else '✅ LOW RISK'} - Diabetes Mellitus</h2>
            <p style="margin:0.5rem 0 0 0; font-size:1.1rem;">
                Risk Probability: <strong>{confidence:.1f}%</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Detailed metrics
        st.markdown("### Risk Stratification Metrics")
        metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
        
        with metric_col1:
            st.markdown(f"""
            <div class="clinical-metric">
                <h3>Risk Score</h3>
                <div class="value">{confidence:.1f}%</div>
                <div class="unit">Probability</div>
            </div>
            """, unsafe_allow_html=True)
        
        with metric_col2:
            st.markdown(f"""
            <div class="clinical-metric">
                <h3>Classification</h3>
                <div class="value" style="font-size:1.5rem;">{'HIGH' if prediction == 1 else 'LOW'}</div>
                <div class="unit">Risk Category</div>
            </div>
            """, unsafe_allow_html=True)
        
        with metric_col3:
            st.markdown(f"""
            <div class="clinical-metric">
                <h3>Confidence</h3>
                <div class="value">{max(probability[0], probability[1])*100:.1f}%</div>
                <div class="unit">Model Certainty</div>
            </div>
            """, unsafe_allow_html=True)
        
        with metric_col4:
            model_acc = roc_auc * 100
            st.markdown(f"""
            <div class="clinical-metric">
                <h3>Model Accuracy</h3>
                <div class="value">{model_acc:.1f}%</div>
                <div class="unit">ROC-AUC</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Probability visualization
        st.markdown("### Risk Distribution")
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=['No Diabetes', 'Diabetes'],
            y=[probability[0]*100, probability[1]*100],
            marker_color=['#28a745', '#dc3545'] if prediction == 1 else ['#28a745', '#6c757d'],
            text=[f'{probability[0]*100:.1f}%', f'{probability[1]*100:.1f}%'],
            textposition='auto',
            textfont=dict(size=16, color='white', family='Arial Black'),
            hovertemplate='<b>%{x}</b><br>Probability: %{y:.1f}%<extra></extra>'
        ))
        
        fig.update_layout(
            title=dict(
                text="Diabetes Risk Probability Distribution",
                font=dict(size=18, color='#0066cc', family='Arial')
            ),
            yaxis_title="Probability (%)",
            yaxis=dict(range=[0, 100], gridcolor='#e9ecef'),
            xaxis=dict(tickfont=dict(size=14)),
            plot_bgcolor='white',
            paper_bgcolor='white',
            height=350,
            margin=dict(t=50, b=50, l=50, r=50)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Clinical recommendations
        st.markdown("### 🏥 Clinical Recommendations")
        
        if prediction == 1:
            st.markdown("""
            <div class="medical-card">
                <h3>⚠️ High Risk Detected - Immediate Actions Required</h3>
                
                <h4>🔬 Diagnostic Confirmation</h4>
                <ul>
                    <li><strong>Fasting Plasma Glucose (FPG)</strong> - Confirm ≥126 mg/dL on two occasions</li>
                    <li><strong>HbA1c Test</strong> - Verify ≥6.5% with certified laboratory method</li>
                    <li><strong>Oral Glucose Tolerance Test (OGTT)</strong> - 2-hour value ≥200 mg/dL if indicated</li>
                    <li><strong>Random Plasma Glucose</strong> - If symptomatic, confirm ≥200 mg/dL</li>
                </ul>
                
                <h4>👨‍⚕️ Clinical Referral</h4>
                <ul>
                    <li><strong>Endocrinology Consultation</strong> - For diabetes management plan</li>
                    <li><strong>Ophthalmology</strong> - Baseline dilated eye examination</li>
                    <li><strong>Nephrology</strong> - If signs of renal dysfunction (eGFR, ACR)</li>
                    <li><strong>Cardiology</strong> - Cardiovascular risk assessment</li>
                </ul>
                
                <h4>💊 Treatment Considerations</h4>
                <ul>
                    <li>Lifestyle modifications (diet, exercise, weight management)</li>
                    <li>Pharmacotherapy evaluation (Metformin as first-line if appropriate)</li>
                    <li>Blood pressure control (target <130/80 mmHg)</li>
                    <li>Lipid management (statin therapy consideration)</li>
                </ul>
                
                <h4>📅 Monitoring Plan</h4>
                <ul>
                    <li><strong>Follow-up:</strong> Within 1-2 weeks for lab confirmation</li>
                    <li><strong>HbA1c monitoring:</strong> Every 3 months until stable, then every 6 months</li>
                    <li><strong>SMBG:</strong> Self-monitoring blood glucose as indicated by treatment plan</li>
                    <li><strong>Complication screening:</strong> Annual comprehensive foot exam, annual dilated eye exam</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="medical-card">
                <h3>✅ Low Risk - Preventive Care Recommendations</h3>
                
                <h4>🔍 Continued Monitoring</h4>
                <ul>
                    <li><strong>Annual screening</strong> recommended for individuals ≥35 years or with risk factors</li>
                    <li><strong>HbA1c or FPG</strong> every 1-3 years depending on risk profile</li>
                    <li><strong>BMI monitoring</strong> at routine visits</li>
                    <li><strong>Blood pressure</strong> monitoring per standard guidelines</li>
                </ul>
                
                <h4>🥗 Lifestyle Counseling</h4>
                <ul>
                    <li>Maintain healthy body weight (BMI 18.5-24.9 kg/m²)</li>
                    <li>Regular physical activity (150 minutes/week moderate intensity)</li>
                    <li>Balanced diet rich in vegetables, whole grains, lean proteins</li>
                    <li>Limit refined carbohydrates and added sugars</li>
                </ul>
                
                <h4>⚠️ Risk Factor Management</h4>
                <ul>
                    <li>Address modifiable risk factors (obesity, sedentary lifestyle)</li>
                    <li>Optimize management of hypertension and dyslipidemia if present</li>
                    <li>Smoking cessation if applicable</li>
                    <li>Stress management and adequate sleep</li>
                </ul>
                
                <h4>📅 Follow-up Schedule</h4>
                <ul>
                    <li><strong>Routine screening:</strong> Every 1-3 years based on risk factors</li>
                    <li><strong>Immediate re-assessment:</strong> If symptoms develop (polyuria, polydipsia, unexplained weight loss)</li>
                    <li><strong>Patient education:</strong> Warning signs of diabetes to watch for</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        # ADA criteria reference
        st.markdown("""
        <div class="medical-card">
            <h3>📖 ADA Diagnostic Criteria for Diabetes Mellitus</h3>
            <table style="width:100%; border-collapse: collapse;">
                <tr style="background-color: #f8f9fa;">
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">Test</th>
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">Normal</th>
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">Prediabetes</th>
                    <th style="padding: 12px; border: 1px solid #dee2e6; text-align: left;">Diabetes</th>
                </tr>
                <tr>
                    <td style="padding: 12px; border: 1px solid #dee2e6;"><strong>HbA1c</strong></td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">&lt;5.7%</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">5.7-6.4%</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">≥6.5%</td>
                </tr>
                <tr style="background-color: #f8f9fa;">
                    <td style="padding: 12px; border: 1px solid #dee2e6;"><strong>Fasting Glucose</strong></td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">&lt;100 mg/dL</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">100-125 mg/dL</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">≥126 mg/dL</td>
                </tr>
                <tr>
                    <td style="padding: 12px; border: 1px solid #dee2e6;"><strong>2-hr OGTT</strong></td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">&lt;140 mg/dL</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">140-199 mg/dL</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">≥200 mg/dL</td>
                </tr>
                <tr style="background-color: #f8f9fa;">
                    <td style="padding: 12px; border: 1px solid #dee2e6;"><strong>Random Glucose</strong></td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">-</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">-</td>
                    <td style="padding: 12px; border: 1px solid #dee2e6;">≥200 mg/dL + symptoms</td>
                </tr>
            </table>
            <p style="margin-top: 1rem; font-size: 0.9rem; color: #6c757d;">
                <em>Reference: American Diabetes Association. Standards of Medical Care in Diabetes—2024. Diabetes Care. 2024;47(Suppl. 1)</em>
            </p>
        </div>
        """, unsafe_allow_html=True)

# =============================================================================
# TAB 2: CLINICAL ANALYTICS
# =============================================================================
with tab2:
    st.markdown("## 📈 Clinical Analytics Dashboard")
    
    st.markdown("""
    <div class="medical-card">
        <h3>Model Performance Metrics</h3>
        <p>Performance evaluation on independent validation cohort</p>
    </div>
    """, unsafe_allow_html=True)
    
    metrics = metadata['test_metrics']
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="clinical-metric">
            <h3>ROC-AUC</h3>
            <div class="value">{metrics['roc_auc']:.4f}</div>
            <div class="unit">Area Under Curve</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="clinical-metric">
            <h3>Accuracy</h3>
            <div class="value">{metrics['accuracy']*100:.2f}%</div>
            <div class="unit">Overall Correctness</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="clinical-metric">
            <h3>Sensitivity</h3>
            <div class="value">{metrics['recall']*100:.2f}%</div>
            <div class="unit">True Positive Rate</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="clinical-metric">
            <h3>Precision</h3>
            <div class="value">{metrics['precision']*100:.2f}%</div>
            <div class="unit">Positive Predictive Value</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Confusion matrix
    st.markdown("### Confusion Matrix Analysis")
    cm = metadata['confusion_matrix']
    
    cm_data = [
        ['True Negative', f"{cm['tn']:,}", 'Correctly identified non-diabetic'],
        ['False Positive', f"{cm['fp']:,}", 'Incorrectly flagged as diabetic'],
        ['False Negative', f"{cm['fn']:,}", 'Missed diabetic cases'],
        ['True Positive', f"{cm['tp']:,}", 'Correctly identified diabetic']
    ]
    
    cm_df = pd.DataFrame(cm_data, columns=['Classification', 'Count', 'Clinical Meaning'])
    st.table(cm_df)
    
    # Clinical interpretation
    specificity = cm['tn'] / (cm['tn'] + cm['fp'])
    npv = cm['tn'] / (cm['tn'] + cm['fn'])
    
    st.markdown(f"""
    <div class="medical-card">
        <h3>Clinical Performance Interpretation</h3>
        <ul>
            <li><strong>Specificity:</strong> {specificity*100:.2f}% - Probability that non-diabetic patients test negative</li>
            <li><strong>Negative Predictive Value:</strong> {npv*100:.2f}% - Probability that negative result is truly non-diabetic</li>
            <li><strong>F1-Score:</strong> {metrics['f1_score']:.4f} - Harmonic mean of precision and recall</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# =============================================================================
# TAB 3: BATCH SCREENING
# =============================================================================
with tab3:
    st.markdown("## 📋 Population Screening Module")
    
    st.markdown("""
    <div class="medical-card">
        <h3>Bulk Patient Screening</h3>
        <p>Upload patient cohort data for batch risk assessment</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Expected format
    st.markdown("### 📄 Required CSV Format")
    example_df = pd.DataFrame([{
        'patient_id': 'PT001',
        'gender': 'Male',
        'age': 45,
        'hypertension': 0,
        'heart_disease': 0,
        'smoking_history': 'never',
        'bmi': 28.5,
        'HbA1c_level': 6.2,
        'blood_glucose_level': 140
    }])
    st.dataframe(example_df, use_container_width=True)
    
    uploaded_file = st.file_uploader("📤 Upload Patient Cohort (CSV)", type=['csv'])
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success(f"✓ Successfully loaded {len(df)} patient records")
            
            if st.button("🔬 Perform Batch Analysis", type="primary", use_container_width=True):
                with st.spinner("Analyzing patient cohort..."):
                    # Encode and process
                    df_processed = df.copy()
                    df_processed['gender_encoded'] = extras["gender_encoder"].transform(df['gender'])
                    df_processed['smoking_encoded'] = extras["smoking_encoder"].transform(df['smoking_history'])
                    
                    feature_cols = ['gender_encoded', 'age', 'hypertension', 'heart_disease',
                                  'smoking_encoded', 'bmi', 'HbA1c_level', 'blood_glucose_level']
                    X = df_processed[feature_cols].values
                    X_scaled = extras["scaler"].transform(X)
                    
                    predictions = model.predict(X_scaled)
                    probabilities = model.predict_proba(X_scaled)[:, 1]
                    
                    df['Risk_Probability'] = (probabilities * 100).round(1)
                    df['Risk_Category'] = ['HIGH RISK' if p == 1 else 'LOW RISK' for p in predictions]
                    df['Prediction'] = predictions
                    
                    st.markdown("### 📊 Screening Results")
                    st.dataframe(df, use_container_width=True)
                    
                    # Summary statistics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Screened", len(df))
                    with col2:
                        st.metric("High Risk", (predictions == 1).sum(), 
                                delta=f"{(predictions == 1).sum()/len(df)*100:.1f}%")
                    with col3:
                        st.metric("Low Risk", (predictions == 0).sum(),
                                delta=f"{(predictions == 0).sum()/len(df)*100:.1f}%")
                    
                    # Download results
                    csv = df.to_csv(index=False)
                    st.download_button(
                        "📥 Download Screening Report",
                        csv,
                        "diabetes_screening_results.csv",
                        "text/csv",
                        use_container_width=True
                    )
        
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")

# =============================================================================
# TAB 4: CLINICAL GUIDELINES
# =============================================================================
with tab4:
    st.markdown("## 📚 Clinical Guidelines & References")
    
    st.markdown("""
    <div class="medical-card">
        <h3>🏛️ Evidence-Based Guidelines</h3>
        
        <h4>American Diabetes Association (ADA) - 2024</h4>
        <ul>
            <li><strong>Screening:</strong> All adults ≥35 years, earlier if overweight/obese with risk factors</li>
            <li><strong>Diagnosis:</strong> HbA1c ≥6.5%, FPG ≥126 mg/dL, or 2-h OGTT ≥200 mg/dL (confirmed on repeat)</li>
            <li><strong>Prediabetes:</strong> HbA1c 5.7-6.4%, FPG 100-125 mg/dL, or 2-h OGTT 140-199 mg/dL</li>
            <li><strong>Treatment targets:</strong> HbA1c <7% for most adults, individualized based on patient factors</li>
        </ul>
        
        <h4>International Diabetes Federation (IDF)</h4>
        <ul>
            <li>Global diabetes prevalence projected to reach 783 million by 2045</li>
            <li>Early detection and intervention critical for preventing complications</li>
            <li>Comprehensive care approach including education, medication, and lifestyle modification</li>
        </ul>
        
        <h4>World Health Organization (WHO)</h4>
        <ul>
            <li>Diabetes classified as major non-communicable disease</li>
            <li>Emphasis on primary prevention through healthy diet and physical activity</li>
            <li>Universal health coverage should include diabetes screening and management</li>
        </ul>
    </div>
    
    <div class="medical-card">
        <h3>⚠️ AI System Limitations</h3>
        <ul>
            <li><strong>Not diagnostic:</strong> This tool provides risk assessment, not clinical diagnosis</li>
            <li><strong>Validation required:</strong> All positive screens must be confirmed with laboratory testing</li>
            <li><strong>Population-specific:</strong> Model trained on specific populations, may not generalize to all demographics</li>
            <li><strong>Clinical judgment:</strong> Healthcare provider assessment supersedes AI recommendations</li>
            <li><strong>Not real-time:</strong> Does not replace continuous glucose monitoring or point-of-care testing</li>
        </ul>
    </div>
    
    <div class="medical-card">
        <h3>📖 Key References</h3>
        <ol>
            <li>American Diabetes Association. Standards of Medical Care in Diabetes—2024. <em>Diabetes Care</em>. 2024;47(Suppl. 1)</li>
            <li>International Diabetes Federation. IDF Diabetes Atlas, 10th edn. Brussels, Belgium: 2021</li>
            <li>World Health Organization. Global Report on Diabetes. Geneva: WHO, 2016</li>
            <li>UK Prospective Diabetes Study (UKPDS) Group. Intensive blood-glucose control. <em>Lancet</em>. 1998;352:837-853</li>
            <li>Diabetes Prevention Program Research Group. Reduction in incidence of type 2 diabetes. <em>N Engl J Med</em>. 2002;346:393-403</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# =============================================================================
# FOOTER
# =============================================================================
st.markdown('<hr class="medical-divider">', unsafe_allow_html=True)

st.markdown("""
<div class="medical-footer">
    <h3 style="color: #0066cc; margin-top: 0;">🏥 DiabetesCare AI Clinical Decision Support System</h3>
    <p style="margin: 1rem 0;">
        <strong>Version:</strong> 2.0 | 
        <strong>Model Accuracy:</strong> {:.2f}% ROC-AUC | 
        <strong>Last Updated:</strong> November 2024
    </p>
    <p style="margin: 1rem 0; font-size: 0.9rem;">
        <strong>Developed by:</strong> Sahil | <strong>For:</strong> Clinical Research & Educational Purposes
    </p>
    <hr style="border: none; height: 1px; background-color: #dee2e6; margin: 1.5rem 0;">
    <p style="color: #dc3545; font-weight: 600; margin: 0;">
        ⚠️ MEDICAL DISCLAIMER
    </p>
    <p style="font-size: 0.85rem; color: #6c757d; max-width: 800px; margin: 0.5rem auto 0;">
        This AI system is intended for educational, research, and clinical decision support purposes only.
        It is NOT a substitute for professional medical judgment, diagnosis, or treatment.
        All clinical decisions must be made by qualified healthcare professionals based on 
        individual patient assessment, clinical examination, and appropriate laboratory testing.
        Always confirm AI-generated risk assessments with standard diagnostic procedures per 
        ADA guidelines. This tool should not be used as the sole basis for clinical management decisions.
    </p>
    <p style="font-size: 0.85rem; color: #6c757d; margin-top: 1rem;">
        © 2024 DiabetesCare AI. For research and educational use only.
    </p>
</div>
""".format(roc_auc*100), unsafe_allow_html=True)
