"""
Health check script for verifying system setup.

This script validates that all required files and dependencies
are present and working correctly.
"""
import sys
from pathlib import Path


def check_files():
    """Check that required files exist."""
    print("Checking required files...")
    required_files = [
        "models/final_model.joblib",
        "data/diabetes_clean.csv",
        "requirements.txt",
        "app.py"
    ]
    
    all_exist = True
    for file in required_files:
        path = Path(file)
        if path.exists():
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_exist = False
    
    return all_exist


def check_imports():
    """Check that required packages can be imported."""
    print("\nChecking required packages...")
    packages = [
        ("numpy", "numpy"),
        ("pandas", "pandas"),
        ("sklearn", "scikit-learn"),
        ("joblib", "joblib"),
        ("streamlit", "streamlit"),
        ("xgboost", "xgboost")
    ]
    
    all_imported = True
    for package_name, install_name in packages:
        try:
            __import__(package_name)
            print(f"✓ {install_name}")
        except ImportError:
            print(f"✗ {install_name} - NOT INSTALLED")
            all_imported = False
    
    return all_imported


def check_model():
    """Check that the model can be loaded."""
    print("\nChecking model loading...")
    try:
        import joblib
        model = joblib.load("models/final_model.joblib")
        print("✓ Model loaded successfully")
        return True
    except Exception as e:
        print(f"✗ Model loading failed: {e}")
        return False


def main():
    """Run all health checks."""
    print("=" * 60)
    print("Diabetes Prediction System - Health Check")
    print("=" * 60)
    
    files_ok = check_files()
    imports_ok = check_imports()
    model_ok = check_model()
    
    print("\n" + "=" * 60)
    if files_ok and imports_ok and model_ok:
        print("✓ All checks passed! System is ready.")
        print("=" * 60)
        return 0
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        print("=" * 60)
        return 1


if __name__ == "__main__":
    sys.exit(main())
