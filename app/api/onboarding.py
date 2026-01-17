from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.student_profile import StudentProfile
from app.schemas.student_profile import (
    Stage1Personal,
    Stage2Education,
    Stage3Technical,
    Stage4Learning,
    Stage5Financial
)

router = APIRouter(
    prefix="/onboarding",
    tags=["Onboarding"]
)

# ---------------------------------------------------
# STAGE 1 — PERSONAL PROFILE (CREATE STUDENT)
# ---------------------------------------------------
@router.post("/stage-1")
def create_stage1_profile(
    data: Stage1Personal,
    db: Session = Depends(get_db)
):
    existing = db.query(StudentProfile).filter(
        StudentProfile.email == data.email
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    profile = StudentProfile(**data.dict())
    db.add(profile)
    db.commit()
    db.refresh(profile)

    return {
        "message": "Stage 1 completed — profile created",
        "student_id": profile.id
    }


# ---------------------------------------------------
# STAGE 2 — EDUCATION PROFILE
# ---------------------------------------------------
@router.put("/stage-2/{student_id}")
def update_stage2_education(
    student_id: str,
    data: Stage2Education,
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in data.dict().items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)

    return {
        "message": "Stage 2 completed — education profile updated",
        "student_id": student_id
    }


# ---------------------------------------------------
# STAGE 3 — TECHNICAL PROFILE
# ---------------------------------------------------
@router.put("/stage-3/{student_id}")
def update_stage3_technical(
    student_id: str,
    data: Stage3Technical,
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in data.dict().items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)

    return {
        "message": "Stage 3 completed — technical profile updated",
        "student_id": student_id
    }


# ---------------------------------------------------
# STAGE 4 — LEARNING PROFILE
# ---------------------------------------------------
@router.put("/stage-4/{student_id}")
def update_stage4_learning(
    student_id: str,
    data: Stage4Learning,
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in data.dict().items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)

    return {
        "message": "Stage 4 completed — learning profile updated",
        "student_id": student_id
    }


# ---------------------------------------------------
# STAGE 5 — FINANCIAL PROFILE
# ---------------------------------------------------
@router.put("/stage-5/{student_id}")
def update_stage5_financial(
    student_id: str,
    data: Stage5Financial,
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(
        StudentProfile.id == student_id
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in data.dict().items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)

    return {
        "message": "Stage 5 completed — financial profile updated",
        "student_id": student_id
    }



