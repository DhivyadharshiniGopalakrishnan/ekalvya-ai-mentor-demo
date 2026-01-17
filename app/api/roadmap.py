from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.student_profile import StudentProfile
from app.services.readiness_engine import evaluate_readiness
from app.services.roadmap_engine import generate_roadmap

router = APIRouter(
    prefix="/roadmap",
    tags=["Learning Roadmap"]
)

@router.get("/{student_id}")
def get_learning_roadmap(student_id: str, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    readiness = evaluate_readiness(profile)
    roadmap = generate_roadmap(profile, readiness)

    return {
        "student_id": student_id,
        "readiness": readiness,
        "roadmap": roadmap
    }
