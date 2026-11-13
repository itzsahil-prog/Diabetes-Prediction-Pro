"""
Download CDC Diabetes Health Indicators Dataset
================================================

Automatically downloads the CDC BRFSS 2015 dataset (253,680 samples, 21 features)
from UCI Machine Learning Repository and prepares it for use.

This is a MUCH better dataset than Pima Indians:
- 330x more samples (253,680 vs 768)
- 2.6x more features (21 vs 8)
- Diverse US population (not single ethnic group)
- Recent data (2015 vs 1990s)
- No missing values (vs heavy imputation needed)

Usage:
    python download_cdc_dataset.py

Requirements:
    pip install ucimlrepo pandas
"""

import os
import sys

def main():
    try:
        from ucimlrepo import fetch_ucirepo
        import pandas as pd
    except ImportError:
        print("❌ Error: Required packages not installed")
        print("📦 Installing ucimlrepo...")
        os.system("pip install ucimlrepo pandas")
        from ucimlrepo import fetch_ucirepo
        import pandas as pd

    print("=" * 70)
    print("CDC DIABETES HEALTH INDICATORS DATASET DOWNLOADER")
    print("=" * 70)
    print()
    
    print("📥 Downloading from UCI Machine Learning Repository...")
    print("   (This may take 30-60 seconds for 253,680 samples...)")
    
    try:
        # Fetch dataset
        cdc_data = fetch_ucirepo(id=891)
        
        # Extract features and target
        X = cdc_data.data.features
        y = cdc_data.data.targets
        
        # Combine into single DataFrame
        df = pd.concat([X, y], axis=1)
        
        print(f"✅ Downloaded successfully!")
        print()
        
        # Create directory structure
        os.makedirs('data/cdc', exist_ok=True)
        
        # Save raw data
        output_path = 'data/cdc/cdc_diabetes_raw.csv'
        df.to_csv(output_path, index=False)
        
        print(f"💾 Saved to: {output_path}")
        print()
        
        # Display dataset statistics
        print("=" * 70)
        print("📊 DATASET STATISTICS")
        print("=" * 70)
        print(f"Total samples:        {len(df):,}")
        print(f"Total features:       {len(df.columns) - 1} (+ 1 target)")
        print(f"Memory usage:         {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        print(f"File size:            {os.path.getsize(output_path) / 1024**2:.2f} MB")
        print()
        
        # Target distribution
        print("🎯 TARGET VARIABLE (Diabetes_binary):")
        print("-" * 70)
        counts = df['Diabetes_binary'].value_counts()
        total = len(df)
        print(f"   0 (No diabetes):     {counts[0]:>8,} ({counts[0]/total*100:>5.2f}%)")
        print(f"   1 (Diabetes/Pre):    {counts[1]:>8,} ({counts[1]/total*100:>5.2f}%)")
        print()
        
        # Feature list
        print("📋 FEATURES (21 total):")
        print("-" * 70)
        features = [col for col in df.columns if col != 'Diabetes_binary']
        for i, feat in enumerate(features, 1):
            unique_vals = df[feat].nunique()
            print(f"   {i:2d}. {feat:25s} ({unique_vals:>3} unique values)")
        print()
        
        # Data types
        print("🔍 DATA QUALITY:")
        print("-" * 70)
        print(f"   Missing values:      {df.isnull().sum().sum()} (Perfect! ✅)")
        print(f"   Duplicate rows:      {df.duplicated().sum():,}")
        print(f"   Data types:          {df.dtypes.value_counts().to_dict()}")
        print()
        
        # Sample preview
        print("👀 FIRST 3 SAMPLES:")
        print("-" * 70)
        print(df.head(3).to_string())
        print()
        
        print("=" * 70)
        print("✨ NEXT STEPS")
        print("=" * 70)
        print("1. Review: BETTER_DATASETS_ANALYSIS.md")
        print("2. Create: train_cdc.py (adapt from train.py)")
        print("3. Run:    python train_cdc.py")
        print("4. Compare results with Pima Indians dataset")
        print()
        print("💡 This dataset will significantly improve your project:")
        print("   • 330x more training data")
        print("   • Better model generalization")
        print("   • Stronger portfolio credibility")
        print("   • Real-world CDC data")
        print()
        print("=" * 70)
        print("✅ DOWNLOAD COMPLETE!")
        print("=" * 70)
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error downloading dataset: {e}")
        print("\n🔄 Alternative download methods:")
        print("   1. Kaggle: https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset")
        print("   2. UCI: https://archive.ics.uci.edu/dataset/891")
        print("\n💡 If 'ucimlrepo' fails, try: pip install --upgrade ucimlrepo")
        return 1


if __name__ == "__main__":
    sys.exit(main())
