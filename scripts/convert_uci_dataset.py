"""
Converts the UCI Student Performance dataset (student-mat.csv) 
into our application's canonical dataset format.
"""
import sys
import os

# Add the project root to sys.path so we can import from 'ml'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from ml.constants import RAW_DATA_PATH, PROCESSED_DATA_PATH

def main():
    if not os.path.exists(RAW_DATA_PATH):
        print(f"\n[!] Error: Raw dataset not found at '{RAW_DATA_PATH}'.")
        print("Please follow these steps:")
        print("1. Download the dataset from: https://archive.ics.uci.edu/ml/datasets/Student+Performance")
        print("2. Extract the downloaded zip file.")
        print("3. Copy 'student-mat.csv' into the 'data/raw/' folder of this project.")
        print("4. Run this script again.\n")
        return

    print(f"Loading raw data from {RAW_DATA_PATH}...")
    # UCI dataset uses semicolons (;) as separators, not commas
    df = pd.read_csv(RAW_DATA_PATH, sep=';')

    canonical = pd.DataFrame()

    # 1. Attendance (100 - absences scaled)
    max_absences = df['absences'].max() if df['absences'].max() > 0 else 1
    canonical['attendance'] = 100 - (df['absences'] / max_absences * 100)

    # 2. Internal marks (average of G1, G2 scaled to 100)
    canonical['internal_marks'] = ((df['G1'] + df['G2']) / 2) * 5

    # 3. Assignment marks (G2 scaled)
    canonical['assignment_marks'] = df['G2'] * 5

    # 4. Quiz marks (G1 scaled)
    canonical['quiz_marks'] = df['G1'] * 5

    # 5. Previous GPA (based on failures, 0 failures = 4.0, 1 = 3.0, etc.)
    canonical['previous_gpa'] = (4.0 - df['failures']).clip(lower=0.0, upper=4.0)

    # 6. Study hours (studytime mapped to weekly hours: 1->2, 2->5, 3->10, 4->15)
    studytime_map = {1: 2.0, 2: 5.0, 3: 10.0, 4: 15.0}
    canonical['study_hours'] = df['studytime'].map(studytime_map)

    # 7. Previous result (0 failures = PASS, else FAIL)
    canonical['previous_result'] = df['failures'].apply(lambda x: 'PASS' if x == 0 else 'FAIL')

    # 8. Assignment completion (derived from studytime and failures)
    canonical['assignment_completion'] = (df['studytime'] * 20 - df['failures'] * 10).clip(lower=0, upper=100)

    # 9. Target: Final result (G3 >= 10 is PASS)
    canonical['final_result'] = df['G3'].apply(lambda x: 'PASS' if x >= 10 else 'FAIL')

    # Ensure output directory exists
    os.makedirs(os.path.dirname(PROCESSED_DATA_PATH), exist_ok=True)
    
    canonical.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"[+] Successfully converted dataset to {PROCESSED_DATA_PATH}")
    print(f"[+] Total rows: {len(canonical)}")
    print(f"[+] Class distribution:\n{canonical['final_result'].value_counts()}")

if __name__ == "__main__":
    main()