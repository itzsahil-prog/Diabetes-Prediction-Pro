"""
Download Multiple Diabetes Prediction Datasets
================================================

This script downloads 4 high-quality diabetes datasets of varying sizes
to give your project maximum credibility and comparison opportunities.

Datasets Downloaded:
1. Pima Indians (768 samples, 8 features) - Already included ✅
2. CDC BRFSS 2015 (253,680 samples, 21 features) - Production scale
3. Diabetes Prediction 100K (100,000 samples, 9 features) - Large balanced
4. Early Stage Diabetes (520 samples, 16 symptoms) - Clinical symptoms

Usage:
    python download_all_datasets.py

Requirements:
    pip install ucimlrepo kaggle pandas opendatasets
"""

import os
import sys
import pandas as pd

def ensure_packages():
    """Install required packages if not available"""
    packages = {
        'ucimlrepo': 'ucimlrepo',
        'opendatasets': 'opendatasets',
        'kaggle': 'kaggle'
    }
    
    for package, pip_name in packages.items():
        try:
            __import__(package)
        except ImportError:
            print(f"📦 Installing {package}...")
            os.system(f"pip install {pip_name} -q")


def print_header(title):
    """Print formatted section header"""
    print("\n" + "=" * 70)
    print(title.center(70))
    print("=" * 70)


def print_dataset_info(name, samples, features, description):
    """Print formatted dataset information"""
    print(f"\n📊 {name}")
    print(f"   Samples:  {samples:>10,}")
    print(f"   Features: {features:>10}")
    print(f"   {description}")


def download_cdc_brfss():
    """Download CDC BRFSS 2015 dataset (253,680 samples)"""
    print_header("DATASET 1: CDC BRFSS 2015")
    
    try:
        from ucimlrepo import fetch_ucirepo
        
        print("📥 Downloading from UCI Machine Learning Repository...")
        cdc_data = fetch_ucirepo(id=891)
        
        X = cdc_data.data.features
        y = cdc_data.data.targets
        df = pd.concat([X, y], axis=1)
        
        # Create directory
        os.makedirs('data/cdc_brfss', exist_ok=True)
        output_path = 'data/cdc_brfss/cdc_diabetes_253k.csv'
        df.to_csv(output_path, index=False)
        
        print(f"✅ Downloaded: {len(df):,} samples, {len(df.columns)} features")
        print(f"💾 Saved to: {output_path}")
        print(f"📏 File size: {os.path.getsize(output_path) / 1024**2:.2f} MB")
        print(f"🎯 Target: Diabetes_binary (0=no, 1=diabetes/prediabetes)")
        print(f"📊 Class balance: {df['Diabetes_binary'].value_counts().to_dict()}")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Alternative: Download from Kaggle:")
        print("   https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset")
        return False


def download_diabetes_100k():
    """Download Diabetes Prediction 100K dataset"""
    print_header("DATASET 2: Diabetes Prediction 100K")
    
    try:
        import opendatasets as od
        
        print("📥 Downloading from Kaggle...")
        print("⚠️  This requires Kaggle API credentials")
        print("    Setup: https://github.com/Kaggle/kaggle-api#api-credentials")
        
        # Download using opendatasets
        dataset_url = 'https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset'
        
        os.makedirs('data/diabetes_100k', exist_ok=True)
        
        print("\n🔑 Enter Kaggle credentials when prompted...")
        od.download(dataset_url, data_dir='data/diabetes_100k')
        
        # Find and load the CSV
        csv_files = [f for f in os.listdir('data/diabetes_100k/diabetes-prediction-dataset') 
                     if f.endswith('.csv')]
        
        if csv_files:
            csv_path = f'data/diabetes_100k/diabetes-prediction-dataset/{csv_files[0]}'
            df = pd.read_csv(csv_path)
            
            # Copy to standard location
            output_path = 'data/diabetes_100k/diabetes_100k.csv'
            df.to_csv(output_path, index=False)
            
            print(f"✅ Downloaded: {len(df):,} samples, {len(df.columns)} features")
            print(f"💾 Saved to: {output_path}")
            print(f"📏 File size: {os.path.getsize(output_path) / 1024**2:.2f} MB")
            print(f"🎯 Features: {', '.join(df.columns.tolist()[:5])}...")
            
            return True
        else:
            print("❌ CSV file not found in downloaded data")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n💡 Manual download option:")
        print("   1. Go to: https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset")
        print("   2. Click 'Download'")
        print("   3. Extract to: data/diabetes_100k/")
        return False


def download_early_stage_diabetes():
    """Download Early Stage Diabetes dataset (520 samples)"""
    print_header("DATASET 3: Early Stage Diabetes (UCI)")
    
    try:
        from ucimlrepo import fetch_ucirepo
        
        print("📥 Downloading from UCI Machine Learning Repository...")
        early_diabetes = fetch_ucirepo(id=529)
        
        X = early_diabetes.data.features
        y = early_diabetes.data.targets
        df = pd.concat([X, y], axis=1)
        
        # Create directory
        os.makedirs('data/early_stage', exist_ok=True)
        output_path = 'data/early_stage/early_stage_diabetes.csv'
        df.to_csv(output_path, index=False)
        
        print(f"✅ Downloaded: {len(df):,} samples, {len(df.columns)} features")
        print(f"💾 Saved to: {output_path}")
        print(f"📏 File size: {os.path.getsize(output_path) / 1024**2:.2f} MB")
        print(f"🎯 Target: class (Positive/Negative)")
        print(f"📋 Features: Symptom-based (Polyuria, Polydipsia, sudden weight loss, etc.)")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Alternative: Download from UCI:")
        print("   https://archive.ics.uci.edu/ml/datasets/Early+stage+diabetes+risk+prediction+dataset")
        return False


def verify_pima():
    """Verify existing Pima dataset"""
    print_header("DATASET 4: Pima Indians (Current)")
    
    pima_path = 'data/diabetes_raw.csv'
    if os.path.exists(pima_path):
        df = pd.read_csv(pima_path, header=None)
        print(f"✅ Already included: {len(df):,} samples, {len(df.columns)} features")
        print(f"💾 Location: {pima_path}")
        print(f"📏 File size: {os.path.getsize(pima_path) / 1024:.2f} KB")
        print(f"🎯 Target: Outcome (0=no diabetes, 1=diabetes)")
        return True
    else:
        print("⚠️  Pima dataset not found at expected location")
        return False


def create_summary():
    """Create dataset comparison summary"""
    print_header("DATASET COMPARISON SUMMARY")
    
    datasets = []
    
    # Check each dataset
    if os.path.exists('data/diabetes_raw.csv'):
        df = pd.read_csv('data/diabetes_raw.csv', header=None)
        datasets.append({
            'name': 'Pima Indians',
            'samples': len(df),
            'features': len(df.columns) - 1,
            'path': 'data/diabetes_raw.csv',
            'type': 'Clinical measurements'
        })
    
    if os.path.exists('data/cdc_brfss/cdc_diabetes_253k.csv'):
        df = pd.read_csv('data/cdc_brfss/cdc_diabetes_253k.csv')
        datasets.append({
            'name': 'CDC BRFSS 2015',
            'samples': len(df),
            'features': len(df.columns) - 1,
            'path': 'data/cdc_brfss/cdc_diabetes_253k.csv',
            'type': 'Health indicators survey'
        })
    
    if os.path.exists('data/diabetes_100k/diabetes_100k.csv'):
        df = pd.read_csv('data/diabetes_100k/diabetes_100k.csv')
        datasets.append({
            'name': 'Diabetes 100K',
            'samples': len(df),
            'features': len(df.columns) - 1,
            'path': 'data/diabetes_100k/diabetes_100k.csv',
            'type': 'Demographic + clinical'
        })
    
    if os.path.exists('data/early_stage/early_stage_diabetes.csv'):
        df = pd.read_csv('data/early_stage/early_stage_diabetes.csv')
        datasets.append({
            'name': 'Early Stage Diabetes',
            'samples': len(df),
            'features': len(df.columns) - 1,
            'path': 'data/early_stage/early_stage_diabetes.csv',
            'type': 'Symptom-based questionnaire'
        })
    
    if datasets:
        print(f"\n{'Dataset':<25} {'Samples':<12} {'Features':<10} {'Type':<30}")
        print("-" * 80)
        for ds in datasets:
            print(f"{ds['name']:<25} {ds['samples']:<12,} {ds['features']:<10} {ds['type']:<30}")
        
        print(f"\n📊 Total datasets available: {len(datasets)}")
        print(f"📁 Total samples combined: {sum(d['samples'] for d in datasets):,}")
        
        # Save summary
        summary_df = pd.DataFrame(datasets)
        summary_path = 'data/datasets_summary.csv'
        summary_df.to_csv(summary_path, index=False)
        print(f"💾 Summary saved to: {summary_path}")
    else:
        print("⚠️  No datasets found")


def main():
    print("=" * 70)
    print("DIABETES DATASETS - MULTI-DOWNLOADER".center(70))
    print("=" * 70)
    print("\n🎯 Goal: Download 4 diverse diabetes datasets for comprehensive analysis")
    print()
    
    # Ensure packages
    ensure_packages()
    
    results = {
        'CDC BRFSS (253K)': False,
        'Diabetes 100K': False,
        'Early Stage (520)': False,
        'Pima Indians (768)': False
    }
    
    # Dataset 1: CDC BRFSS
    results['CDC BRFSS (253K)'] = download_cdc_brfss()
    
    # Dataset 2: Diabetes 100K
    results['Diabetes 100K'] = download_diabetes_100k()
    
    # Dataset 3: Early Stage Diabetes
    results['Early Stage (520)'] = download_early_stage_diabetes()
    
    # Dataset 4: Verify Pima
    results['Pima Indians (768)'] = verify_pima()
    
    # Create comparison summary
    create_summary()
    
    # Final report
    print_header("DOWNLOAD COMPLETE")
    
    print("\n📊 Download Results:")
    for name, success in results.items():
        status = "✅" if success else "❌"
        print(f"   {status} {name}")
    
    success_count = sum(results.values())
    print(f"\n🎯 Successfully downloaded: {success_count}/4 datasets")
    
    if success_count >= 2:
        print("\n✨ Great! You now have multiple datasets to:")
        print("   • Compare model performance across different data sources")
        print("   • Validate your pipeline scales from 520 to 253K samples")
        print("   • Show comprehensive analysis in your portfolio")
        print("   • Demonstrate understanding of data diversity")
    
    print("\n📚 Next Steps:")
    print("   1. Review: data/datasets_summary.csv")
    print("   2. Read: MULTI_DATASET_GUIDE.md (if available)")
    print("   3. Train models on each dataset")
    print("   4. Compare results in your README")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
