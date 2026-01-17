from sqlalchemy import Column, String, Integer, Boolean, JSON, Float, DateTime
from sqlalchemy.sql import func
from app.db.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class StudentProfile(Base):
    __tablename__ = "student_profile"

    id = Column(String, primary_key=True, default=generate_uuid)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Stage 1 — Personal Profile
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=True)
    age = Column(Integer)
    gender = Column(String)
    city = Column(String)
    state = Column(String)
    tier = Column(String)
    native_language = Column(String)

    # Stage 2 — Education Profile
    current_status = Column(String)
    qualification = Column(String)
    field_of_study = Column(String)
    college_name = Column(String)
    year_of_study = Column(String)
    graduation_year = Column(Integer)
    cgpa_percentage = Column(Float)
    academic_performance = Column(String)

    # Stage 3 — Technical Profile
    programming_experience = Column(Boolean)
    known_languages = Column(JSON)
    years_of_experience = Column(Float)
    confidence_level = Column(Integer)
    completed_courses = Column(JSON)
    projects_built = Column(JSON)
    github_profile = Column(String)
    linkedin_profile = Column(String)
    technical_skills = Column(JSON)
    laptop_access = Column(Boolean)
    internet_quality = Column(String)

    # Stage 4 — Learning Profile
    primary_goal = Column(String)
    target_role = Column(String)
    target_companies = Column(JSON)
    salary_expectation = Column(String)
    timeline = Column(String)
    weekly_time_commitment = Column(Integer)
    learning_pace = Column(String)
    preferred_learning_style = Column(JSON)
    flexibility_preference = Column(String)
    motivation_level = Column(Integer)
    biggest_challenge = Column(String)
    dropped_out_before = Column(Boolean)
    dropout_reason = Column(String)

    # Stage 5 — Financial Profile
    budget_willingness = Column(String)
    monthly_budget = Column(Integer)
    paid_course_preference = Column(String)
    certification_importance = Column(String)
    certification_budget = Column(Integer)
    willing_to_pay_for = Column(JSON)
    financial_aid_needed = Column(Boolean)
    scholarship_interest = Column(Boolean)
    currently_employed = Column(Boolean)
    family_support = Column(Boolean)
