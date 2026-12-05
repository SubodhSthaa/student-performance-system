"""Constants defining the ML feature set and paths."""

# The order of features is critical. The model expects them in this exact order.
FEATURE_COLUMNS = [
    "attendance",
    "internal_marks",
    "assignment_marks",
    "quiz_marks",
    "previous_gpa",
    "study_hours",
    "previous_result",
    "assignment_completion"
]

TARGET_COLUMN = "final_result"

# Groupings for the Scikit-Learn Preprocessor
NUMERICAL_FEATURES = [
    "attendance",
    "internal_marks",
    "assignment_marks",
    "quiz_marks",
    "previous_gpa",
    "study_hours",
    "assignment_completion"
]

CATEGORICAL_FEATURES = [
    "previous_result"
]

# Paths
RAW_DATA_PATH = "data/raw/student-mat.csv"
PROCESSED_DATA_PATH = "data/processed/canonical_dataset.csv"