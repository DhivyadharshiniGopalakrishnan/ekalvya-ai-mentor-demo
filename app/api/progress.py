from fastapi import APIRouter

from app.services.motivation_engine import calculate_engagement

router = APIRouter(
    prefix="/progress",
    tags=["Motivation & Progress"]
)

# In-memory demo progress store
PROGRESS_DATA = {}

@router.post("/{student_id}")
def update_progress(
    student_id: str,
    tasks_assigned: int,
    tasks_completed: int,
    quiz_attempted: bool,
    streak_days: int
):
    progress = {
        "tasks_assigned": tasks_assigned,
        "tasks_completed": tasks_completed,
        "quiz_attempted": quiz_attempted,
        "streak_days": streak_days
    }

    PROGRESS_DATA[student_id] = progress
    analysis = calculate_engagement(progress)

    return {
        "student_id": student_id,
        **analysis
    }


@router.get("/{student_id}")
def get_progress(student_id: str):
    progress = PROGRESS_DATA.get(student_id)

    if not progress:
        return {
            "message": "No progress data yet",
            "engagement_score": 0,
            "burnout_risk": "Unknown"
        }

    return {
        "student_id": student_id,
        **calculate_engagement(progress)
    }
