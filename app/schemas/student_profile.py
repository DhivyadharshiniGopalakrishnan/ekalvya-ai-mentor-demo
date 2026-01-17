from pydantic import BaseModel, EmailStr
from typing import Optional, List

class Stage1Personal(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str]
    age: int
    gender: Optional[str]
    city: str
    state: str
    tier: str
    native_language: str


class Stage2Education(BaseModel):
    current_status: str
    qualification: str
    field_of_study: str
    college_name: str
    year_of_study: str
    graduation_year: int
    cgpa_percentage: float
    academic_performance: str 

class Stage3Technical(BaseModel):
    programming_experience: bool
    known_languages: list[str]
    years_of_experience: float
    confidence_level: int
    completed_courses: list
    projects_built: list
    github_profile: str | None = None
    linkedin_profile: str | None = None
    technical_skills: dict
    laptop_access: bool
    internet_quality: str

class Stage4Learning(BaseModel):
    primary_goal: str
    target_role: str
    target_companies: list[str]
    salary_expectation: str
    timeline: str
    weekly_time_commitment: int
    learning_pace: str
    preferred_learning_style: list[str]
    flexibility_preference: str
    motivation_level: int
    biggest_challenge: str
    dropped_out_before: bool
    dropout_reason: str | None = None

class Stage5Financial(BaseModel):
    budget_willingness: str
    monthly_budget: int
    paid_course_preference: str
    certification_importance: str
    certification_budget: int
    willing_to_pay_for: list[str]
    financial_aid_needed: bool
    scholarship_interest: bool
    currently_employed: bool
    family_support: bool

