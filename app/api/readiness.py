from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.student_profile import StudentProfile
from app.services.readiness_engine import evaluate_readiness

router = APIRouter(
    prefix="/readiness",
    tags=["Career Readiness"]
)

@router.get("/{student_id}")
def get_readiness(student_id: str, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return evaluate_readiness(profile)

