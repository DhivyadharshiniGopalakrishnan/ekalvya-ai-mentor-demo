from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.student_profile import StudentProfile
from app.services.readiness_engine import evaluate_readiness
from app.services.resource_engine import recommend_resources

router = APIRouter(
    prefix="/resources",
    tags=["Learning Resources"]
)

@router.get("/{student_id}")
def get_resources(student_id: str, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    readiness = evaluate_readiness(profile)
    resources = recommend_resources(
        readiness["missing_skills"],
        profile.preferred_learning_style
    )

    return {
        "target_role": profile.target_role,
        "missing_skills": readiness["missing_skills"],
        "resources": resources
    }
