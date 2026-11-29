"""
DiabetesCare AI - Streamlit Cloud Entry Point
Redirects to the professional medical interface
"""

import streamlit as st

st.set_page_config(
    page_title="DiabetesCare AI",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
# 🏥 DiabetesCare AI - Clinical Decision Support System

## Welcome to DiabetesCare AI

This application provides advanced diabetes risk assessment using state-of-the-art machine learning.

## 🎯 Available Applications

We provide multiple interfaces for different use cases:

### 1. 🏥 **Professional Medical Interface** (Recommended)
**File:** `app_medical.py`

The clinical-grade interface designed for healthcare professionals:
- Professional medical design with ADA guidelines
- Comprehensive clinical recommendations
- Batch patient screening
- Evidence-based risk assessment
- **Model Accuracy:** 97.88% ROC-AUC

### 2. 🤖 **Advanced AI Model Interface**
**File:** `app_best_model.py`

Access to all 3 trained models:
- Optimized Ensemble (97.88% AUC)
- Diabetes 100K Model (97.63% AUC)
- Pima Indians Baseline (80.7% AUC)

### 3. 📊 **Original Pima Dataset Interface**
**File:** `app.py`

Classic interface with the traditional Pima Indians dataset.

---

## 🚀 To Deploy on Streamlit Cloud

1. Go to your app settings on Streamlit Cloud
2. Set the **Main file path** to one of:
   - `app_medical.py` (Recommended - Professional medical interface)
   - `app_best_model.py` (All 3 models)
   - `app.py` (Original Pima model)

---

## 📦 GitHub Repository

**Repository:** [github.com/itzsahil-prog/Diabetes-Prediction-Pro](https://github.com/itzsahil-prog/Diabetes-Prediction-Pro)

---

## ⚠️ Medical Disclaimer

This AI system is for educational and research purposes only. It is NOT intended for clinical diagnosis or treatment decisions. Always consult qualified healthcare professionals for medical advice.

---

**Developed by:** Sahil  
**Model Performance:** 97.88% ROC-AUC (Optimized Ensemble)

---

## 🔧 Configuration Instructions

Since you're seeing this page, you need to configure which app to run:

### Option 1: Via Streamlit Cloud Dashboard
1. Go to your app on Streamlit Cloud
2. Click "Settings" → "General"
3. Under "Main file path", change from `streamlit_app.py` to:
   - `app_medical.py` ✅ **Recommended**
   - Or `app_best_model.py`
   - Or `app.py`
4. Save and redeploy

### Option 2: Run Locally
```bash
# Professional medical interface (recommended)
streamlit run app_medical.py

# Or all 3 models interface
streamlit run app_best_model.py

# Or original Pima interface
streamlit run app.py
```

---

## 📊 Model Comparison

| Model | ROC-AUC | Samples | Interface |
|-------|---------|---------|-----------|
| **Optimized Ensemble** | **97.88%** | 100,000 | app_medical.py, app_best_model.py |
| Diabetes 100K | 97.63% | 100,000 | app_best_model.py |
| Pima Indians | 80.7% | 768 | app.py, app_best_model.py |

---

✅ **For best experience, deploy `app_medical.py`**
""")

st.info("👆 Please configure your Streamlit Cloud app to use one of the main app files listed above.")
