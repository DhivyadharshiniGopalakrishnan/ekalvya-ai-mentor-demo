def calculate_engagement(progress):
    """
    progress = {
        "tasks_assigned": int,
        "tasks_completed": int,
        "quiz_attempted": bool,
        "streak_days": int
    }
    """

    completion_rate = (
        progress["tasks_completed"] / progress["tasks_assigned"]
        if progress["tasks_assigned"] > 0 else 0
    )

    score = 0
    score += completion_rate * 50          # 50%
    score += (20 if progress["quiz_attempted"] else 0)
    score += min(progress["streak_days"] * 5, 30)  # max 30%

    score = int(min(score, 100))

    if score < 40:
        risk = "High"
        message = "You're falling behind. Let's slow down and refocus."
    elif score < 70:
        risk = "Medium"
        message = "Good progress, but consistency can be improved."
    else:
        risk = "Low"
        message = "Great job! You're on track. Keep going!"

    return {
        "engagement_score": score,
        "burnout_risk": risk,
        "motivation_message": message
    }
