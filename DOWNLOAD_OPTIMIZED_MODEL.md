# 📥 Download Optimized Model

The optimized ensemble model file (`final_model.joblib`) is **114 MB** and exceeds GitHub's file size limit.

## Option 1: Train the Model Yourself (Recommended)

```bash
# Install required packages
pip install xgboost lightgbm catboost optuna

# Train the optimized model (takes ~10-12 minutes)
python train_optimized_model.py
```

This will create `models/optimized/final_model.joblib` automatically.

## Option 2: Download Pre-trained Model

### Via Google Drive (Coming Soon)
The pre-trained model will be available on Google Drive.

### Via GitHub Releases (Coming Soon)
Large files will be available in the Releases section.

## Model File Location

After training or downloading, the model should be at:
```
models/optimized/final_model.joblib
```

## Verify Installation

After obtaining the model, verify it works:

```bash
# Run the Streamlit app
streamlit run app_best_model.py
```

The app should load without errors and show the optimized model option.

## Model Specifications

- **Size**: 114 MB
- **Type**: Voting Ensemble (5 models)
- **Performance**: 97.88% ROC-AUC
- **Training Data**: 100,000 samples
- **Features**: 8 clinical indicators

## Alternative: Use Smaller Models

If you don't need the absolute best performance, use the pre-included models:

1. **Diabetes 100K Model** (97.63% AUC) - Already included
2. **Pima Indians Model** (80.7% AUC) - Already included

Both are available in the app without additional downloads.

## Technical Details

The optimized model includes:
- XGBoost Classifier
- LightGBM Classifier  
- CatBoost Classifier
- Random Forest Classifier
- Gradient Boosting Classifier

All combined in a weighted voting ensemble with isotonic calibration.

## Need Help?

If you encounter issues:
1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Check you have ~500 MB free disk space
3. Run training with verbose output to see progress
4. Open an issue on GitHub if problems persist

---

**Note**: The other supporting files (scaler, encoders, metadata) are small and included in the repository.
