from fastapi import APIRouter
from app.services.question_bank import QUESTION_BANK
from app.services.assessment_engine import next_level, evaluate_assessment

router = APIRouter(
    prefix="/assessment",
    tags=["Adaptive Assessment"]
)

# In-memory demo session (hackathon-safe)
SESSION = {
    "level": "MEDIUM",
    "responses": []
}

@router.get("/question")
def get_question():
    level = SESSION["level"]
    question = QUESTION_BANK[level][0]

    return {
        "difficulty": level,
        "question": question["question"],
        "options": question["options"]
    }


@router.post("/answer")
def submit_answer(answer_index: int):
    level = SESSION["level"]
    question = QUESTION_BANK[level][0]

    correct = answer_index == question["answer"]
    SESSION["responses"].append({"correct": correct})

    SESSION["level"] = next_level(level, correct)

    if len(SESSION["responses"]) >= 10:
        result = evaluate_assessment(SESSION["responses"])
        SESSION["responses"] = []
        SESSION["level"] = "MEDIUM"
        return {"assessment_complete": True, **result}

    return {
        "correct": correct,
        "next_difficulty": SESSION["level"]
    }
