"""
Unit tests for model loading and prediction functionality.
"""
import pytest
import numpy as np
import joblib
from pathlib import Path


@pytest.fixture
def model_path():
    """Return path to the trained model."""
    return Path("models/final_model.joblib")


@pytest.fixture
def sample_input():
    """Return sample input data for testing."""
    return np.array([[6, 148, 72, 35, 0, 33.6, 0.627, 50]])


def test_model_exists(model_path):
    """Test that the model file exists."""
    assert model_path.exists(), "Model file not found"


def test_model_loads(model_path):
    """Test that the model can be loaded."""
    model = joblib.load(model_path)
    assert model is not None


def test_model_prediction_shape(model_path, sample_input):
    """Test that model returns predictions of correct shape."""
    model = joblib.load(model_path)
    predictions = model.predict(sample_input)
    assert predictions.shape == (1,)


def test_model_prediction_range(model_path, sample_input):
    """Test that predictions are in valid range (0 or 1)."""
    model = joblib.load(model_path)
    predictions = model.predict(sample_input)
    assert predictions[0] in [0, 1]


def test_model_probability_shape(model_path, sample_input):
    """Test that probability predictions have correct shape."""
    model = joblib.load(model_path)
    probabilities = model.predict_proba(sample_input)
    assert probabilities.shape == (1, 2)


def test_model_probability_range(model_path, sample_input):
    """Test that probabilities are in valid range [0, 1]."""
    model = joblib.load(model_path)
    probabilities = model.predict_proba(sample_input)
    assert np.all(probabilities >= 0) and np.all(probabilities <= 1)


def test_model_probability_sum(model_path, sample_input):
    """Test that probabilities sum to 1."""
    model = joblib.load(model_path)
    probabilities = model.predict_proba(sample_input)
    assert np.allclose(probabilities.sum(axis=1), 1.0)


@pytest.mark.parametrize("feature_idx,value", [
    (0, 0),   # Pregnancies
    (1, 85),  # Glucose
    (2, 66),  # BloodPressure
    (3, 29),  # SkinThickness
    (4, 0),   # Insulin
    (5, 26.6), # BMI
    (6, 0.351), # DiabetesPedigreeFunction
    (7, 31),  # Age
])
def test_model_with_various_inputs(model_path, feature_idx, value):
    """Test model with various input values."""
    model = joblib.load(model_path)
    test_input = np.array([[6, 148, 72, 35, 0, 33.6, 0.627, 50]])
    test_input[0, feature_idx] = value
    predictions = model.predict(test_input)
    assert predictions.shape == (1,)


def test_model_batch_prediction(model_path):
    """Test model with batch input."""
    model = joblib.load(model_path)
    batch_input = np.array([
        [6, 148, 72, 35, 0, 33.6, 0.627, 50],
        [1, 85, 66, 29, 0, 26.6, 0.351, 31],
        [8, 183, 64, 0, 0, 23.3, 0.672, 32]
    ])
    predictions = model.predict(batch_input)
    assert predictions.shape == (3,)
