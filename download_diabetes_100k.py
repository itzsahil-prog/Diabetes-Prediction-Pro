"""
Download Diabetes Prediction 100K Dataset from Kaggle
======================================================

Downloads the 100,000-sample diabetes prediction dataset using kagglehub.

This dataset includes:
- 100,000 patient records
- 9 features (age, gender, BMI, hypertension, heart disease, smoking, HbA1c, glucose)
- Balanced 50/50 class split
- Modern clinical variables

Usage:
    python download_diabetes_100k.py

Requirements:
    pip install kagglehub pandas
"""

import os
import sys
import shutil

def main():
    print("=" * 70)
    print("DIABETES 100K DATASET DOWNLOADER".center(70))
    print("=" * 70)
    print()
    
    # Install kagglehub if not available
    try:
        import kagglehub
    except ImportError:
        print("📦 Installing kagglehub...")
        os.system("pip install kagglehub -q")
        import kagglehub
    
    import pandas as pd
    
    print("📥 Downloading from Kaggle...")
    print("   Source: iammustafatz/diabetes-prediction-dataset")
    print("   This may take 1-2 minutes...")
    print()
    
    try:
        # Download dataset
        path = kagglehub.dataset_download("iammustafatz/diabetes-prediction-dataset")
        
        print(f"✅ Downloaded to: {path}")
        print()
        
        # Find CSV file
        csv_files = []
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.endswith('.csv'):
                    csv_files.append(os.path.join(root, file))
        
        if not csv_files:
            print("❌ No CSV files found in downloaded data")
            return 1
        
        # Load the dataset
        csv_path = csv_files[0]
        print(f"📂 Found CSV: {os.path.basename(csv_path)}")
        df = pd.read_csv(csv_path)
        
        # Create target directory
        os.makedirs('data/diabetes_100k', exist_ok=True)
        
        # Copy to project directory
        output_path = 'data/diabetes_100k/diabetes_100k.csv'
        df.to_csv(output_path, index=False)
        
        print()
        print("=" * 70)
        print("DATASET INFORMATION")
        print("=" * 70)
        print(f"Total samples:        {len(df):,}")
        print(f"Total features:       {len(df.columns) - 1} (+ 1 target)")
        print(f"Memory usage:         {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        print(f"File size:            {os.path.getsize(output_path) / 1024**2:.2f} MB")
        print()
        
        # Feature list
        print("📋 FEATURES:")
        print("-" * 70)
        for i, col in enumerate(df.columns, 1):
            dtype = df[col].dtype
            unique = df[col].nunique()
            if col == 'diabetes':
                print(f"   → {col:<25} (TARGET: {unique} classes)")
            else:
                print(f"   {i:2d}. {col:<25} ({dtype}, {unique} unique values)")
        print()
        
        # Target distribution
        if 'diabetes' in df.columns:
            print("🎯 TARGET VARIABLE (diabetes):")
            print("-" * 70)
            counts = df['diabetes'].value_counts()
            total = len(df)
            for label, count in counts.items():
                print(f"   {label}: {count:>8,} ({count/total*100:>5.2f}%)")
        print()
        
        # Data quality
        print("🔍 DATA QUALITY:")
        print("-" * 70)
        missing = df.isnull().sum().sum()
        duplicates = df.duplicated().sum()
        print(f"   Missing values:      {missing}")
        print(f"   Duplicate rows:      {duplicates:,}")
        print()
        
        # Sample data
        print("👀 FIRST 3 SAMPLES:")
        print("-" * 70)
        print(df.head(3).to_string())
        print()
        
        print("=" * 70)
        print("✅ DOWNLOAD COMPLETE!")
        print("=" * 70)
        print(f"💾 Saved to: {output_path}")
        print()
        print("📊 This dataset is ideal for:")
        print("   • Balanced training (no class imbalance)")
        print("   • Modern clinical variables (HbA1c)")
        print("   • Large-scale validation (100K samples)")
        print("   • Gender diversity analysis")
        print()
        print("🚀 Next Steps:")
        print("   1. Create train_100k.py (adapt from train.py)")
        print("   2. Modify feature names for this dataset")
        print("   3. Run training: python train_100k.py")
        print("   4. Compare with Pima/CDC results")
        print()
        
        # Save metadata
        metadata = {
            'dataset': 'Diabetes Prediction 100K',
            'samples': len(df),
            'features': len(df.columns) - 1,
            'source': 'Kaggle - iammustafatz',
            'download_path': path,
            'project_path': output_path,
            'columns': df.columns.tolist(),
            'dtypes': df.dtypes.astype(str).to_dict(),
            'missing_values': int(missing),
            'duplicates': int(duplicates)
        }
        
        import json
        with open('data/diabetes_100k/metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print("📄 Metadata saved to: data/diabetes_100k/metadata.json")
        print()
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error downloading dataset: {e}")
        print("\n🔄 Troubleshooting:")
        print("   1. Check internet connection")
        print("   2. Verify Kaggle access (may need to login)")
        print("   3. Try manual download:")
        print("      https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
