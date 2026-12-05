"""Handles saving and loading of ML models."""
import os
import joblib
from datetime import datetime

# Base directory for saved models
MODELS_DIR = "trained_models"

def save_model(pipeline, model_name):
    """Saves a scikit-learn pipeline with a timestamped filename."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{model_name}_{timestamp}.joblib"
    filepath = os.path.join(MODELS_DIR, filename)
    
    joblib.dump(pipeline, filepath)
    print(f"[+] Model saved to {filepath}")
    return filepath

def load_latest_model(model_prefix="RandomForest"):
    """Loads the most recently trained model of a given type."""
    if not os.path.exists(MODELS_DIR):
        raise FileNotFoundError(f"Model directory '{MODELS_DIR}' not found. Train a model first.")
        
    # Find all matching files and sort by timestamp (newest first)
    files = [f for f in os.listdir(MODELS_DIR) if f.startswith(model_prefix) and f.endswith(".joblib")]
    if not files:
        raise FileNotFoundError(f"No saved models found for '{model_prefix}'.")
        
    files.sort(reverse=True)
    latest_file = os.path.join(MODELS_DIR, files[0])
    
    print(f"[+] Loading model: {latest_file}")
    return joblib.load(latest_file)