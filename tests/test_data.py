"""
Unit tests for data loading and validation.
"""
import pytest
import pandas as pd
from pathlib import Path


@pytest.fixture
def data_path():
    """Return path to the clean dataset."""
    return Path("data/diabetes_clean.csv")


@pytest.fixture
def raw_data_path():
    """Return path to the raw dataset."""
    return Path("data/diabetes_raw.csv")


def test_data_file_exists(data_path):
    """Test that data file exists."""
    assert data_path.exists(), "Data file not found"


def test_data_loads(data_path):
    """Test that data can be loaded."""
    df = pd.read_csv(data_path)
    assert df is not None
    assert not df.empty


def test_data_shape(data_path):
    """Test that data has expected number of rows and columns."""
    df = pd.read_csv(data_path)
    assert df.shape[0] > 0, "Data has no rows"
    assert df.shape[1] == 9, f"Expected 9 columns, got {df.shape[1]}"


def test_data_columns(data_path):
    """Test that data has expected column names."""
    df = pd.read_csv(data_path)
    expected_columns = [
        'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
        'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
    ]
    assert list(df.columns) == expected_columns


def test_outcome_values(data_path):
    """Test that Outcome column only contains 0 and 1."""
    df = pd.read_csv(data_path)
    assert df['Outcome'].isin([0, 1]).all()


def test_no_missing_values(data_path):
    """Test that there are no missing values."""
    df = pd.read_csv(data_path)
    assert not df.isnull().any().any(), "Data contains missing values"


def test_positive_values(data_path):
    """Test that all values are non-negative."""
    df = pd.read_csv(data_path)
    numeric_cols = df.columns.drop('Outcome')
    assert (df[numeric_cols] >= 0).all().all(), "Data contains negative values"


def test_glucose_range(data_path):
    """Test that glucose values are in reasonable range."""
    df = pd.read_csv(data_path)
    assert df['Glucose'].min() > 0, "Glucose cannot be zero"
    assert df['Glucose'].max() < 300, "Glucose value unusually high"


def test_bmi_range(data_path):
    """Test that BMI values are in reasonable range."""
    df = pd.read_csv(data_path)
    assert df['BMI'].min() > 0, "BMI cannot be zero"
    assert df['BMI'].max() < 100, "BMI value unusually high"


def test_age_range(data_path):
    """Test that age values are in reasonable range."""
    df = pd.read_csv(data_path)
    assert df['Age'].min() >= 21, "Dataset should only contain adults"
    assert df['Age'].max() < 120, "Age value unrealistic"


def test_class_balance(data_path):
    """Test that dataset has reasonable class distribution."""
    df = pd.read_csv(data_path)
    class_counts = df['Outcome'].value_counts()
    minority_ratio = class_counts.min() / class_counts.sum()
    assert minority_ratio > 0.2, "Dataset is too imbalanced"


def test_raw_data_exists(raw_data_path):
    """Test that raw data file exists."""
    assert raw_data_path.exists(), "Raw data file not found"


def test_data_types(data_path):
    """Test that columns have correct data types."""
    df = pd.read_csv(data_path)
    assert df['Pregnancies'].dtype in ['int64', 'int32']
    assert df['Age'].dtype in ['int64', 'int32']
    assert df['Outcome'].dtype in ['int64', 'int32']
    assert df['BMI'].dtype in ['float64', 'float32']
