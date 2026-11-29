# Frequently Asked Questions (FAQ)

## General Questions

### Q: What is DiabetesCare AI?
**A:** DiabetesCare AI is a machine learning-based clinical decision support system that predicts diabetes risk based on patient health indicators. It achieves 97.63% ROC-AUC accuracy on a 100,000-sample dataset.

### Q: Is this a medical device?
**A:** No. This is an educational and research project. It is NOT intended for clinical diagnosis or treatment decisions. Always consult healthcare professionals for medical advice.

### Q: Can I use this for real patients?
**A:** No. This tool is for educational and demonstration purposes only. For actual patient care, use FDA-approved medical devices and consult qualified healthcare professionals.

## Technical Questions

### Q: Which Python version do I need?
**A:** Python 3.11 or higher is recommended. The project has been tested on Python 3.11, 3.12, and 3.14.

### Q: How do I install the application?
**A:** See [INSTALLATION.md](INSTALLATION.md) for detailed instructions. Quick start:
```bash
git clone https://github.com/itzsahil-prog/Diabetes-Prediction-Pro.git
cd Diabetes-Prediction-Pro
pip install -r requirements.txt
streamlit run app_medical.py
```

### Q: Which app should I run?
**A:** 
- **app_medical.py**: Professional medical interface (recommended)
- **app_best_model.py**: Access to all 3 models
- **app.py**: Original Pima Indians interface

### Q: Why is SHAP explainer not available?
**A:** SHAP requires additional dependencies that may not be available in all environments (like Streamlit Cloud). The app works perfectly without it, just without detailed feature explanations.

## Model Questions

### Q: What's the difference between the models?
**A:**
- **Standard Clinical (100K)**: 97.63% ROC-AUC, 100,000 samples, available on cloud
- **Optimized Ensemble**: 97.88% ROC-AUC, 100,000 samples, requires local training (114MB)
- **Pima Baseline**: 80.7% ROC-AUC, 768 samples, classic dataset

### Q: How do I train the optimized model?
**A:**
```bash
pip install xgboost lightgbm catboost optuna
python train_optimized_model.py
```
This takes about 10-12 minutes.

### Q: What features does the model use?
**A:** For the 100K model:
- Gender, Age, Hypertension, Heart Disease
- Smoking History, BMI
- HbA1c Level, Blood Glucose Level

### Q: How accurate is the model?
**A:** The Standard Clinical Model achieves:
- ROC-AUC: 97.63%
- Accuracy: 92.52%
- Precision: 67.02%
- Recall: 64.82%

## Deployment Questions

### Q: Can I deploy this on Streamlit Cloud?
**A:** Yes! See [STREAMLIT_CLOUD_DEPLOYMENT.md](STREAMLIT_CLOUD_DEPLOYMENT.md) for instructions. Use `app_medical.py` as the main file.

### Q: Why can't I use the optimized model on Streamlit Cloud?
**A:** The optimized model file is 114MB, which exceeds GitHub's 100MB file size limit. The app automatically falls back to the Standard Clinical Model (97.63% ROC-AUC), which is still excellent.

### Q: How do I deploy on my own server?
**A:** 
```bash
# Install dependencies
pip install -r requirements.txt

# Run with custom host/port
streamlit run app_medical.py --server.address=0.0.0.0 --server.port=8080
```

## Data Questions

### Q: Where does the training data come from?
**A:**
- **Pima Indians**: Classic UCI ML Repository dataset (768 samples)
- **Diabetes 100K**: Kaggle Diabetes Health Indicators Dataset (100,000 samples)

### Q: Can I use my own dataset?
**A:** Yes! You can retrain the model with your own data. See the training scripts (`train.py`, `train_100k_simple.py`) for examples.

### Q: Does the app store patient data?
**A:** No. All predictions are computed in real-time and no data is stored or transmitted to external servers.

## Usage Questions

### Q: How do I make a prediction?
**A:** 
1. Launch the app
2. Enter patient information in the form
3. Click "Perform Risk Analysis"
4. Review the results and clinical recommendations

### Q: Can I do batch predictions?
**A:** Yes! Use the "Batch Screening" tab to upload a CSV file with multiple patients.

### Q: What does "High Risk" mean?
**A:** It means the model predicts a high probability of diabetes based on the input features. This should be confirmed with laboratory tests per ADA guidelines.

## Contributing Questions

### Q: Can I contribute to this project?
**A:** Yes! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines. Contributions are welcome!

### Q: How do I report a bug?
**A:** Open an issue on GitHub using the bug report template. Include:
- Description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)

### Q: Can I add new features?
**A:** Yes! Open a feature request issue first to discuss, then submit a pull request.

## Performance Questions

### Q: Why is the app slow?
**A:** 
- First load caches the model (takes a few seconds)
- Subsequent predictions are fast (<100ms)
- Batch processing is optimized for multiple patients

### Q: How many predictions can it handle?
**A:** The batch processing module can handle thousands of patients efficiently. For production use, consider setting up a REST API.

### Q: Can I run this on a Raspberry Pi?
**A:** Yes, but model training will be slow. Pre-trained models work fine on Raspberry Pi 4+.

## Troubleshooting

### Q: "ModuleNotFoundError: No module named 'streamlit'"
**A:** Install dependencies: `pip install -r requirements.txt`

### Q: "Port 8501 is already in use"
**A:** Use a different port: `streamlit run app_medical.py --server.port=8502`

### Q: App won't start on Streamlit Cloud
**A:** Ensure:
- Main file is set correctly (`app_medical.py`)
- requirements.txt is in the repository root
- All dependencies are listed in requirements.txt

### Q: Getting "IndentationError"
**A:** Pull the latest version: `git pull origin main`

## Legal/Ethical Questions

### Q: Is this HIPAA compliant?
**A:** This is a demonstration project, not a production healthcare system. For HIPAA compliance, you would need to implement additional security measures, audit logs, encryption, and access controls.

### Q: Can I use this commercially?
**A:** The code is MIT licensed, so you can use it commercially. However, you must:
- Not market it as a medical device
- Include appropriate disclaimers
- Follow all applicable healthcare regulations
- Get proper FDA/regulatory approvals if used clinically

### Q: What about patient privacy?
**A:** The app doesn't store data, but if you deploy it:
- Ensure secure data transmission (HTTPS)
- Implement proper access controls
- Follow data protection regulations (GDPR, HIPAA, etc.)
- Get patient consent

## Still Have Questions?

- Check the [documentation files](/)
- Open an issue on [GitHub](https://github.com/itzsahil-prog/Diabetes-Prediction-Pro/issues)
- Review the code and comments
