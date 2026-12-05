"""
Exploratory Data Analysis (EDA) Script.
Generates visualizations to understand the dataset before training.
"""
import sys
import os

# Add the project root to sys.path so we can import from 'ml'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
import matplotlib
# Use 'Agg' backend to prevent GUI windows from popping up when saving images
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
import seaborn as sns

from ml.data_loader import load_dataset
from ml.constants import NUMERICAL_FEATURES, TARGET_COLUMN, FEATURE_COLUMNS

# Output directory for the plots
OUTPUT_DIR = os.path.join("static", "images", "eda")

def generate_eda_plots():
    # 1. Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 2. Load the data
    print("Loading canonical dataset...")
    df = load_dataset()
    
    # Set a clean visual style
    sns.set_theme(style="whitegrid")

    # ==========================================
    # PLOT 1: Class Distribution (Target Variable)
    # ==========================================
    print("Generating Class Distribution plot...")
    plt.figure(figsize=(6, 4))
    # We use a bar chart instead of a pie chart because it's easier to compare heights
    ax = sns.countplot(data=df, x=TARGET_COLUMN, palette="viridis")
    plt.title("Distribution of Final Results (PASS vs FAIL)")
    plt.xlabel("Final Result")
    plt.ylabel("Number of Students")
    
    # Add numbers on top of the bars
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', 
                    (p.get_x() + p.get_width() / 2., p.get_height()), 
                    ha='center', va='center', xytext=(0, 5), textcoords='offset points')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "1_class_distribution.png"))
    plt.close()

    # ==========================================
    # PLOT 2: Correlation Heatmap
    # ==========================================
    print("Generating Correlation Heatmap...")
    plt.figure(figsize=(10, 8))
    
    # Calculate correlation (need to temporarily encode target as 0/1 for correlation)
    df_corr = df.copy()
    df_corr[TARGET_COLUMN] = df_corr[TARGET_COLUMN].map({'PASS': 1, 'FAIL': 0})
    # Encode previous_result
    df_corr['previous_result'] = df_corr['previous_result'].map({'PASS': 1, 'FAIL': 0})
    
    # Select only numerical columns for correlation
    corr_matrix = df_corr[NUMERICAL_FEATURES + ['previous_result', TARGET_COLUMN]].corr()
    
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
    plt.title("Correlation Heatmap (Features vs Final Result)")
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "2_correlation_heatmap.png"))
    plt.close()

    # ==========================================
    # PLOT 3: Feature Distributions
    # ==========================================
    print("Generating Feature Distributions...")
    # Create a grid of histograms for all numerical features
    df[NUMERICAL_FEATURES].hist(figsize=(12, 10), bins=20, color='skyblue', edgecolor='black')
    plt.suptitle("Distribution of Numerical Features", y=1.02, fontsize=16)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "3_feature_distributions.png"))
    plt.close()

    print(f"\n[+] EDA Complete! Plots saved to: {OUTPUT_DIR}")
    print("You can now view these images in your file explorer or include them in your report.")

if __name__ == "__main__":
    # Make sure we have seaborn installed
    try:
        import seaborn
    except ImportError:
        print("Error: 'seaborn' is required for EDA. Please install it by running:")
        print("pip install seaborn")
        sys.exit(1)
        
    generate_eda_plots()