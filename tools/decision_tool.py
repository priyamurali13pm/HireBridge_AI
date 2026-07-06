# Calculates the overall career readiness verdict
def career_verdict(total_missing_weight):
    """
    Return the career verdict based on missing skill weight.
    """

    if total_missing_weight <= 10:
        return "✅ Ready to Apply"

    elif total_missing_weight <= 20:
        return "🟡 Almost Ready"

    elif total_missing_weight <= 35:
        return "🟠 Need More Preparation"

    else:
        return "🔴 High Risk Application"