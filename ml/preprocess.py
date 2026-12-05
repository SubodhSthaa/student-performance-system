"""Builds the Scikit-Learn preprocessing pipeline."""
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

from ml.constants import NUMERICAL_FEATURES, CATEGORICAL_FEATURES

def build_preprocessor():
    """
    Builds a preprocessing pipeline.
    Numerical features: Fill missing with median, then scale (mean=0, std=1).
    Categorical features: Fill missing with most frequent, then One-Hot Encode.
    """
    # 1. Numerical Pipeline
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    # 2. Categorical Pipeline
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', drop='if_binary'))
    ])

    # 3. Combine them
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, NUMERICAL_FEATURES),
            ('cat', categorical_transformer, CATEGORICAL_FEATURES)
        ])
    
    return preprocessor