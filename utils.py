def classify_topic(probability):
    if probability >= 0.80:
        return "🟢 Strong"

    elif probability >= 0.50:
        return "🟡 Medium"

    return "🔴 Weak"


def calculate_study_time(probability):
    """
    Returns recommended study time in hours.
    """

    if probability < 0.30:
        return 2

    elif probability < 0.60:
        return 1.5

    return 1


def calculate_readiness(probabilities):
    """
    Overall readiness score.
    """

    return sum(probabilities) / len(probabilities)