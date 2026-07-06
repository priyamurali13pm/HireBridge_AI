def calculate_readiness_score(total_missing_weight):
    """
    Calculate a career readiness score out of 100.
    """

    score = 100 - (total_missing_weight * 2)

    score = max(0, min(score, 100))

    return score