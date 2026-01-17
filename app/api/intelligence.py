from fastapi import APIRouter, HTTPException
from app.models.student_profile import StudentProfile
from app.db.deps import get_db
from sqlalchemy.orm import Session
from fastapi import Depends

router = APIRouter(tags=["Intelligence"])

# -----------------------------
# READINESS
# -----------------------------
@router.get("/readiness/{student_id}")
def readiness(student_id: str, db: Session = Depends(get_db)):
    student = db.query(StudentProfile).filter(StudentProfile.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    score = 55
    missing = ["Projects", "Advanced Programming"]

    return {
        "readiness_score": score,
        "status": "Needs Upskilling",
        "missing_skills": missing
    }


# -----------------------------
# ROADMAP
# -----------------------------
@router.get("/roadmap/{student_id}")
def roadmap(student_id: str):
    return {
        "duration_weeks": 26,
        "phases": [
            {"phase": "Foundation", "weeks": "1–6", "focus": "Programming Basics"},
            {"phase": "Core Skills", "weeks": "7–14", "focus": "Projects & DSA"},
            {"phase": "Advanced", "weeks": "15–22", "focus": "Specialization"},
            {"phase": "Placement", "weeks": "23–26", "focus": "Interviews"}
        ]
    }


# -----------------------------
# RESOURCES
# -----------------------------
@router.get("/resources/{student_id}")
def resources(student_id: str):
    return {
        "resources": [
            {"title": "Python Basics", "platform": "YouTube", "cost": "Free"},
            {"title": "DSA Practice", "platform": "LeetCode", "cost": "Free"},
            {"title": "System Design Intro", "platform": "Blog", "cost": "Free"}
        ]
    }


# -----------------------------
# MOTIVATION / PROGRESS
# -----------------------------
@router.post("/progress/{student_id}")
def progress(
    student_id: str,
    tasks_assigned: int,
    tasks_completed: int,
    quiz_attempted: bool,
    streak_days: int
):
    engagement = int((tasks_completed / tasks_assigned) * 100)

    return {
        "engagement_score": engagement,
        "burnout_risk": "Low" if engagement > 50 else "High",
        "motivation_message": "Keep going! You're doing well."
    }
