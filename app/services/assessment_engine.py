from app.services.question_bank import QUESTION_BANK

LEVEL_ORDER = ["EASY", "MEDIUM", "HARD"]

def next_level(current, correct):
    idx = LEVEL_ORDER.index(current)
    if correct and idx < len(LEVEL_ORDER) - 1:
        return LEVEL_ORDER[idx + 1]
    if not correct and idx > 0:
        return LEVEL_ORDER[idx - 1]
    return current


def evaluate_assessment(responses):
    correct = sum(1 for r in responses if r["correct"])
    score = int((correct / len(responses)) * 100)

    if score < 40:
        level = "Beginner"
    elif score < 75:
        level = "Intermediate"
    else:
        level = "Advanced"

    return {
        "skill_score": score,
        "level": level
    }
