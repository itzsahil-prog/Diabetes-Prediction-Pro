# Installation Guide

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git
- 500 MB free disk space

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/itzsahil-prog/Diabetes-Prediction-Pro.git
cd Diabetes-Prediction-Pro
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the Application

**Professional Medical Interface (Recommended):**
```bash
streamlit run app_medical.py
```

**All Models Interface:**
```bash
streamlit run app_best_model.py
```

**Original Pima Interface:**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Advanced Installation

### Training the Optimized Model

If you want to use the optimized ensemble model (97.88% ROC-AUC):

```bash
# Install additional dependencies
pip install xgboost lightgbm catboost optuna

# Train the model (~10-12 minutes)
python train_optimized_model.py
```

### Using Specific Python Version

```bash
# With Python 3.11
python3.11 -m venv venv
venv/bin/activate
pip install -r requirements.txt
```

## Troubleshooting

### Common Issues

**Issue: "ModuleNotFoundError"**
```bash
pip install -r requirements.txt --upgrade
```

**Issue: "Port already in use"**
```bash
streamlit run app_medical.py --server.port=8502
```

**Issue: "SHAP explainer not available"**
This is expected on Streamlit Cloud. The app works without it.

### Platform-Specific

**Windows:**
- Use PowerShell or Command Prompt
- Ensure Python is in PATH

**macOS:**
- May need to use `python3` instead of `python`
- Install Xcode Command Line Tools if needed

**Linux:**
- Install python3-venv if not available
- May need sudo for system-wide installation

## Verification

Test the installation:

```bash
python -c "import streamlit; import pandas; import sklearn; print('Installation successful!')"
```

## Updating

Pull latest changes:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstallation

```bash
# Deactivate virtual environment
deactivate

# Remove directory
cd ..
rm -rf Diabetes-Prediction-Pro  # Linux/macOS
# or
rmdir /s Diabetes-Prediction-Pro  # Windows
```

## Need Help?

- Check [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines
- Open an issue on GitHub
- Review documentation in the `docs/` folder
