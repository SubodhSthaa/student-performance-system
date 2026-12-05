"""Maps ML probabilities to Risk Levels."""

def calculate_risk(probability_of_pass):
    """
    Returns risk level based on the probability of passing.
    Thresholds are documented for the project report.
    """
    if probability_of_pass >= 0.75:
        return "LOW"       # High chance of passing
    elif probability_of_pass >= 0.40:
        return "MEDIUM"    # Borderline
    else:
        return "HIGH"      # High chance of failing