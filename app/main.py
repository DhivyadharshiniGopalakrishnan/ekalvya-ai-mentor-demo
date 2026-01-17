from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import onboarding, intelligence
from app.db.database import engine, Base
from app.models import student_profile

app = FastAPI(title="EKALVYA Backend API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CREATE TABLES
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "EKALVYA backend is running"}

app.include_router(onboarding.router)
app.include_router(intelligence.router)


