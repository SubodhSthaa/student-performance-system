"""
Trains and compares four ML models using Cross-Validation.
Selects the best model based on F1-Score (to handle class imbalance) and saves it.
"""
import sys
import os
import json

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import make_scorer, f1_score

from ml.data_loader import load_dataset
from ml.constants import FEATURE_COLUMNS, TARGET_COLUMN
from ml.preprocess import build_preprocessor
from ml.registry import save_model

def train_models():
    print("Loading dataset...")
    df = load_dataset()
    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # 1. Split into Train (80%) and Test (20%)
    # stratify=y ensures the PASS/FAIL ratio is the same in both sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 2. Define the models
    models = {
        "LogisticRegression": LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000),
        "DecisionTree": DecisionTreeClassifier(class_weight='balanced', random_state=42, max_depth=5),
        "RandomForest": RandomForestClassifier(class_weight='balanced', random_state=42, n_estimators=100),
        "KNN": KNeighborsClassifier(n_neighbors=5)
    }

    # 3. Define Cross-Validation Strategy
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    # 4. Define custom scorer for F1-Score targeting the 'FAIL' class
    # Because the early warning system focuses on catching failing students
    f1_fail_scorer = make_scorer(f1_score, pos_label='FAIL')

    best_model_name = None
    best_f1_score = -1
    best_pipeline = None
    results = {}

    print("\n--- Model Training & Cross-Validation (5-Fold) ---")
    
    for name, model in models.items():
        print(f"Training {name}...")
        
        # Create a Pipeline: Preprocessor + Model
        pipeline = Pipeline(steps=[
            ('preprocessor', build_preprocessor()),
            ('classifier', model)
        ])

        # Evaluate using Cross-Validation on the TRAINING set
        scores = cross_val_score(pipeline, X_train, y_train, cv=cv, scoring=f1_fail_scorer)
        
        mean_f1 = scores.mean()
        std_f1 = scores.std()
        print(f" -> CV F1-Score (FAIL class): {mean_f1:.4f} (+/- {std_f1:.4f})")
        
        results[name] = {
            "cv_f1_mean": round(mean_f1, 4),
            "cv_f1_std": round(std_f1, 4)
        }

        # Keep track of the best model
        if mean_f1 > best_f1_score:
            best_f1_score = mean_f1
            best_model_name = name
            best_pipeline = pipeline

    print(f"\n[+] Best Model: {best_model_name} (F1-Score: {best_f1_score:.4f})")

    # 5. Train the best model on the FULL training set
    print(f"Fitting {best_model_name} on the full training set...")
    best_pipeline.fit(X_train, y_train)

    # 6. Save the best model
    save_model(best_pipeline, best_model_name)

    # 7. Save the training results for reporting
    os.makedirs("trained_models", exist_ok=True)
    results_path = os.path.join("trained_models", "cv_results.json")
    with open(results_path, "w") as f:
        json.dump(results, f, indent=4)
    print(f"[+] Cross-validation results saved to {results_path}")

if __name__ == "__main__":
    train_models()