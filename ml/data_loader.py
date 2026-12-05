"""Helper to load and validate the canonical dataset."""
import pandas as pd
import os
from ml.constants import FEATURE_COLUMNS, TARGET_COLUMN, PROCESSED_DATA_PATH

def load_dataset(filepath=PROCESSED_DATA_PATH):
    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Dataset not found at {filepath}. "
            "Please run 'python scripts/convert_uci_dataset.py' first."
        )
    
    df = pd.read_csv(filepath)
    
    # Integrity Check: Ensure all required columns exist
    required_columns = FEATURE_COLUMNS + [TARGET_COLUMN]
    missing_cols = [col for col in required_columns if col not in df.columns]
    
    if missing_cols:
        raise ValueError(f"Dataset is missing required columns: {missing_cols}")
        
    return df