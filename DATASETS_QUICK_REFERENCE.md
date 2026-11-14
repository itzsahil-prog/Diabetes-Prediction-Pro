# 📊 Diabetes Datasets - Quick Reference Card

## 🎯 At a Glance

```
┌─────────────────┬──────────┬──────────┬──────────────┬─────────────┐
│ Dataset         │ Samples  │ Features │ Source       │ Priority    │
├─────────────────┼──────────┼──────────┼──────────────┼─────────────┤
│ Pima Indians    │ 768      │ 8        │ NIDDK        │ ✅ Included │
│ CDC BRFSS       │ 253,680  │ 21       │ CDC Official │ ⭐ GET THIS │
│ Diabetes 100K   │ 100,000  │ 9        │ Kaggle       │ 🎯 Good Add │
│ Early Stage     │ 520      │ 16       │ UCI/Hospital │ 💡 Optional │
└─────────────────┴──────────┴──────────┴──────────────┴─────────────┘
```

---

## 1️⃣ Pima Indians (Current Dataset)

### Quick Facts
- **Size**: 768 samples, 8 features
- **Status**: ✅ Already in your project
- **Location**: `data/diabetes_raw.csv`

### Features
```
1. Pregnancies           - Number of pregnancies
2. Glucose              - Plasma glucose (mg/dL)
3. BloodPressure        - Diastolic BP (mm Hg)
4. SkinThickness        - Triceps skinfold (mm)
5. Insulin              - 2-hour serum insulin (mu U/ml)
6. BMI                  - Body mass index
7. DiabetesPedigreeFunction - Genetic likelihood score
8. Age                  - Age in years
→ Outcome               - 0=no diabetes, 1=diabetes
```

### Characteristics
- ⚠️ Missing data (zeros = impossible values)
- ⚠️ Single demographic (Pima Indian women)
- ✅ Well-documented, classic benchmark
- ✅ Quick to train (~30 seconds)

### Usage
```python
df = pd.read_csv('data/diabetes_raw.csv', header=None)
# Features already cleaned in your project
```

---

## 2️⃣ CDC BRFSS 2015 ⭐ **RECOMMENDED**

### Quick Facts
- **Size**: 253,680 samples, 21 features
- **Status**: ⏳ Download available
- **Download**: `python download_cdc_dataset.py`

### Feature Categories

**Clinical (4)**
```
HighBP          - High blood pressure (0/1)
HighChol        - High cholesterol (0/1)
CholCheck       - Cholesterol check in 5 years (0/1)
BMI             - Body mass index (continuous)
```

**Lifestyle (5)**
```
Smoker          - Smoked 100+ cigarettes lifetime (0/1)
PhysActivity    - Physical activity past 30 days (0/1)
Fruits          - Consumes fruit daily (0/1)
Veggies         - Consumes vegetables daily (0/1)
HvyAlcoholConsump - Heavy alcohol use (0/1)
```

**Health History (8)**
```
Stroke          - Ever had stroke (0/1)
HeartDiseaseorAttack - CHD or MI (0/1)
GenHlth         - General health rating (1-5)
MentHlth        - Mental health days (0-30)
PhysHlth        - Physical unhealthy days (0-30)
DiffWalk        - Difficulty walking (0/1)
Sex             - Gender (0=female, 1=male)
Age             - Age category (1-13)
```

**Socioeconomic (4)**
```
Education       - Education level (1-6)
Income          - Income bracket (1-8)
AnyHealthcare   - Has healthcare coverage (0/1)
NoDocbcCost     - Couldn't see doctor due to cost (0/1)
→ Diabetes_binary - 0=no, 1=diabetes/prediabetes
```

### Characteristics
- ✅ No missing values (clean data!)
- ✅ Diverse US population
- ✅ Official CDC source (highly credible)
- ✅ Modern data (2015)
- ⚠️ Imbalanced (86% no diabetes)
- ⏱️ Longer training (~8 minutes)

### Download & Use
```python
# Option 1: Using download script
python download_cdc_dataset.py

# Option 2: Direct download
from ucimlrepo import fetch_ucirepo
cdc_data = fetch_ucirepo(id=891)
df = pd.concat([cdc_data.data.features, cdc_data.data.targets], axis=1)
df.to_csv('data/cdc_brfss/cdc_diabetes_253k.csv', index=False)
```

### Why This Matters
- 🚀 **330x more data** = much better models
- 🏆 **CDC credibility** = portfolio gold
- 📊 **21 features** = richer analysis
- 🌍 **Diverse population** = better generalization

---

## 3️⃣ Diabetes Prediction 100K

### Quick Facts
- **Size**: 100,000 samples, 9 features
- **Status**: ⏳ Requires Kaggle download
- **Download**: `python download_all_datasets.py`

### Features
```
1. age                  - Age of patient
2. gender               - Male/Female/Other
3. bmi                  - Body mass index
4. hypertension         - Has hypertension (0/1)
5. heart_disease        - Has heart disease (0/1)
6. smoking_history      - Never/Former/Current/Ever/No Info
7. HbA1c_level          - Hemoglobin A1c level
8. blood_glucose_level  - Blood glucose level
→ diabetes              - 0=no, 1=diabetes
```

### Characteristics
- ✅ No missing values
- ✅ Balanced (50/50 split)
- ✅ Modern medical variables (HbA1c)
- ✅ Gender diversity
- ⚠️ Synthetic/aggregated (not raw survey)
- ⏱️ Medium training (~5 minutes)

### Download
```bash
# Requires Kaggle API credentials
python download_all_datasets.py
# or visit: https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset
```

### Why Use This
- ⚖️ **Balanced dataset** = no class imbalance issues
- 🔬 **HbA1c included** = gold standard diabetes test
- 📈 **100K samples** = good for deep learning experiments

---

## 4️⃣ Early Stage Diabetes (Symptom-Based)

### Quick Facts
- **Size**: 520 samples, 16 features
- **Status**: ⏳ Download available
- **Download**: `python download_all_datasets.py`

### Features (All Binary 0/1)
```
1. Polyuria             - Excessive urination
2. Polydipsia           - Excessive thirst
3. sudden_weight_loss   - Unexpected weight loss
4. weakness             - Feeling of weakness
5. Polyphagia           - Excessive hunger
6. Genital_thrush       - Yeast infection
7. visual_blurring      - Blurred vision
8. Itching              - Skin itching
9. Irritability         - Mood irritability
10. delayed_healing     - Slow wound healing
11. partial_paresis     - Partial paralysis
12. muscle_stiffness    - Muscle stiffness
13. Alopecia            - Hair loss
14. Obesity             - Is obese
15. Age                 - Age in years
16. Gender              - Male/Female
→ class                 - Positive/Negative
```

### Characteristics
- ✅ No missing values
- ✅ Symptom-based (different from clinical tests)
- ✅ Small, focused dataset
- ✅ International data (Bangladesh)
- ⚠️ Small sample size (520)
- ⏱️ Very fast training (~15 seconds)
- 🎯 Very high accuracy possible (96%+)

### Download & Use
```python
from ucimlrepo import fetch_ucirepo
early_diabetes = fetch_ucirepo(id=529)
df = pd.concat([early_diabetes.data.features, early_diabetes.data.targets], axis=1)
df.to_csv('data/early_stage/early_stage_diabetes.csv', index=False)
```

### Why Use This
- 💡 **Different approach** = symptom-based vs lab tests
- 🏥 **Clinical relevance** = screening questionnaire
- 🎯 **High performance** = great for demonstrating model capability

---

## 🚀 Download All At Once

### One-Command Download
```bash
python download_all_datasets.py
```

This downloads:
- ✅ CDC BRFSS (253K) via UCI API
- ✅ Diabetes 100K via Kaggle API (requires credentials)
- ✅ Early Stage via UCI API
- ✅ Verifies Pima dataset

### Requirements
```bash
pip install ucimlrepo kaggle pandas opendatasets
```

### For Kaggle Datasets
1. Get API credentials: https://github.com/Kaggle/kaggle-api
2. Save to: `~/.kaggle/kaggle.json`
3. Run download script

---

## 📊 Comparison Matrix

### By Purpose

| Need | Best Dataset | Why |
|------|--------------|-----|
| **Quick prototype** | Pima | Small, fast, well-known |
| **Portfolio credibility** | CDC | Large scale, official source |
| **Balanced training** | 100K | 50/50 split, no imbalance |
| **Symptom screening** | Early Stage | Questionnaire-based |
| **Production scale** | CDC | 253K samples, real survey |

### By Feature Type

| Feature Type | Pima | CDC | 100K | Early Stage |
|--------------|------|-----|------|-------------|
| Clinical measurements | ✅ | ⚠️ | ✅ | ❌ |
| Lifestyle factors | ❌ | ✅ | ⚠️ | ❌ |
| Demographics | ⚠️ | ✅ | ✅ | ⚠️ |
| Symptoms | ❌ | ❌ | ❌ | ✅ |
| Socioeconomic | ❌ | ✅ | ❌ | ❌ |

### By Data Quality

| Aspect | Pima | CDC | 100K | Early Stage |
|--------|------|-----|------|-------------|
| Missing values | ❌ Heavy | ✅ None | ✅ None | ✅ None |
| Class balance | ✅ 65/35 | ⚠️ 86/14 | ✅ 50/50 | ✅ 62/38 |
| Sample size | ⚠️ Small | ✅ Large | ✅ Large | ⚠️ Small |
| Population diversity | ❌ Single | ✅ Diverse | ✅ Diverse | ⚠️ Single |

---

## 💡 Quick Decision Guide

### "I have 1 hour"
→ **Download CDC only**
```bash
python download_cdc_dataset.py
```
✅ Massive portfolio boost  
✅ Minimal effort  

### "I have 3 hours"
→ **CDC + train models**
```bash
python download_cdc_dataset.py
cp train.py train_cdc.py
# Edit train_cdc.py
python train_cdc.py
```
✅ Can claim "validated on 253K samples"

### "I have 1 day"
→ **All datasets + comparison**
```bash
python download_all_datasets.py
# Train on each
python compare_datasets.py
```
✅ Multi-dataset validation story  
✅ Comprehensive portfolio piece  

---

## 📈 Expected Performance

| Dataset | Expected ROC-AUC | Training Time | Best Model |
|---------|-----------------|---------------|------------|
| Pima | 0.80-0.85 | 30 sec | LogReg/RF |
| CDC | 0.82-0.86 | 8 min | XGBoost |
| 100K | 0.87-0.92 | 5 min | RF/XGBoost |
| Early Stage | 0.95-0.99 | 15 sec | LogReg |

---

## 🎯 Priority Ranking

1. **CDC BRFSS** ⭐⭐⭐⭐⭐ - Get this first!
   - Best ROI (1 hour → massive impact)
   - Official source (CDC credibility)
   - Production scale (253K samples)

2. **Diabetes 100K** ⭐⭐⭐⭐ - Strong second
   - Balanced dataset (no imbalance issues)
   - Modern features (HbA1c)
   - Good size (100K)

3. **Early Stage** ⭐⭐⭐ - Nice addition
   - Different approach (symptoms)
   - Shows versatility
   - Very fast (520 samples)

4. **Pima** ⭐⭐⭐ - Keep as baseline
   - Already have it
   - Standard benchmark
   - Comparison point

---

## 📝 File Locations After Download

```
data/
├── diabetes_raw.csv                  # Pima (current)
├── diabetes_clean.csv                # Pima (cleaned)
│
├── cdc_brfss/
│   └── cdc_diabetes_253k.csv         # CDC
│
├── diabetes_100k/
│   └── diabetes_100k.csv             # 100K dataset
│
├── early_stage/
│   └── early_stage_diabetes.csv      # Early Stage
│
└── datasets_summary.csv              # Comparison table
```

---

## 🔗 Official Links

- **CDC BRFSS**: https://archive.ics.uci.edu/dataset/891
- **Diabetes 100K**: https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset
- **Early Stage**: https://archive.ics.uci.edu/ml/datasets/Early+stage+diabetes+risk+prediction+dataset
- **Pima**: https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database

---

**Ready to upgrade? Run `python download_all_datasets.py` now! 🚀**
