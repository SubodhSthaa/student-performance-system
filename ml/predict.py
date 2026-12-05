"""Loads the trained model and makes a single prediction."""
import os
import sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ml.constants import FEATURE_COLUMNS
from ml.registry import load_latest_model

# Global cache for the model so we don't reload it from disk on every request
_MODEL = None

def get_model():
    global _MODEL
    if _MODEL is None:
        # We trained RandomForest as the best model in Module 8
        print("Loading RandomForest model into memory...")
        _MODEL = load_latest_model("RandomForest")
    return _MODEL

def predict_one(features_dict):
    """
    Takes a dictionary of the 8 features.
    Returns: (prediction_string, probability_of_pass)
    """
    model = get_model()
    
    # Convert dictionary to DataFrame with exact feature order
    df = pd.DataFrame([features_dict])[FEATURE_COLUMNS]
    
    # Make prediction
    prediction = model.predict(df)[0]
    
    # Get probability. 
    # model.classes_ will be ['FAIL', 'PASS'] alphabetically.
    # So index 0 is FAIL, index 1 is PASS.
    probabilities = model.predict_proba(df)[0]
    pass_index = list(model.classes_).index('PASS')
    prob_pass = float(probabilities[pass_index])
    
    return prediction, prob_pass