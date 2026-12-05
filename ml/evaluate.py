"""
Evaluates all 4 ML models on the unseen Test Set (20% of data).
Generates Confusion Matrices, Metrics, and Feature Importance plots.
"""
import sys
import os
import json

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
import matplotlib
matplotlib.use('Agg') # Prevents GUI popups
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, ConfusionMatrixDisplay, classification_report
)

from ml.data_loader import load_dataset
from ml.constants import FEATURE_COLUMNS, TARGET_COLUMN
from ml.preprocess import build_preprocessor

# Output directory
OUTPUT_DIR = os.path.join("trained_models", "evaluation")

def evaluate_models():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print("Loading dataset...")
    df = load_dataset()
    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # Use the EXACT SAME split as Module 8 so the comparison is fair
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Define the models (same hyperparameters as Module 8)
    models = {
        "LogisticRegression": LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000),
        "DecisionTree": DecisionTreeClassifier(class_weight='balanced', random_state=42, max_depth=5),
        "RandomForest": RandomForestClassifier(class_weight='balanced', random_state=42, n_estimators=100),
        "KNN": KNeighborsClassifier(n_neighbors=5)
    }

    results = {}

    print("\n--- Evaluating on Test Set (20% Unseen Data) ---")
    
    for name, model in models.items():
        print(f"Evaluating {name}...")
        
        # Build Pipeline
        pipeline = Pipeline(steps=[
            ('preprocessor', build_preprocessor()),
            ('classifier', model)
        ])
        
        # Train on training set
        pipeline.fit(X_train, y_train)
        
        # Predict on unseen test set
        y_pred = pipeline.predict(X_test)
        
        # Calculate metrics specifically for the FAIL class
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, pos_label='FAIL')
        rec = recall_score(y_test, y_pred, pos_label='FAIL')
        f1 = f1_score(y_test, y_pred, pos_label='FAIL')
        
        results[name] = {
            "Accuracy": round(acc, 4),
            "Precision_FAIL": round(prec, 4),
            "Recall_FAIL": round(rec, 4),
            "F1_FAIL": round(f1, 4)
        }

        # Generate and save Confusion Matrix
        plt.figure(figsize=(5, 4))
        cm = confusion_matrix(y_test, y_pred, labels=['PASS', 'FAIL'])
        disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['PASS', 'FAIL'])
        disp.plot(cmap='Blues', ax=plt.gca(), colorbar=False)
        plt.title(f"{name} - Confusion Matrix")
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, f"{name}_confusion_matrix.png"))
        plt.close()
        
        # Save detailed classification report for the best model later
        if name == "RandomForest":
            report = classification_report(y_test, y_pred, target_names=['PASS', 'FAIL'])
            with open(os.path.join(OUTPUT_DIR, "random_forest_report.txt"), "w") as f:
                f.write(report)
            
            # Extract Feature Importance
            # Note: We have 7 numerical + 1 categorical (which one-hot encodes to 1)
            # The preprocessor outputs 8 features total
            classifier = pipeline.named_steps['classifier']
            preprocessor = pipeline.named_steps['preprocessor']
            
            # Get feature names after one-hot encoding
            cat_encoder = preprocessor.named_transformers_['cat'].named_steps['onehot']
            cat_features = cat_encoder.get_feature_names_out(['previous_result']).tolist()
            all_feature_names = [f for f in FEATURE_COLUMNS if f != 'previous_result'] + cat_features
            
            importances = classifier.feature_importances_
            
            # Sort features by importance
            indices = importances.argsort()[::-1]
            sorted_features = [all_feature_names[i] for i in indices]
            sorted_importances = importances[indices]
            
            # Plot Feature Importance
            plt.figure(figsize=(8, 5))
            sns.barplot(x=sorted_importances, y=sorted_features, palette="viridis", hue=sorted_features, legend=False)
            plt.title("Random Forest - Feature Importance")
            plt.xlabel("Importance Score")
            plt.ylabel("Feature")
            plt.tight_layout()
            plt.savefig(os.path.join(OUTPUT_DIR, "random_forest_feature_importance.png"))
            plt.close()

    # Save metrics to JSON
    metrics_path = os.path.join(OUTPUT_DIR, "test_metrics.json")
    with open(metrics_path, "w") as f:
        json.dump(results, f, indent=4)

    print(f"\n[+] Evaluation Complete!")
    print(f"[+] Metrics saved to {metrics_path}")
    print(f"[+] Charts saved to {OUTPUT_DIR}")
    
    print("\n--- Summary Table (FAIL Class) ---")
    print(f"{'Model':<20} | {'Accuracy':<10} | {'Precision':<10} | {'Recall':<10} | {'F1-Score':<10}")
    print("-" * 70)
    for name, metrics in results.items():
        print(f"{name:<20} | {metrics['Accuracy']:<10} | {metrics['Precision_FAIL']:<10} | {metrics['Recall_FAIL']:<10} | {metrics['F1_FAIL']:<10}")

if __name__ == "__main__":
    evaluate_models()