EKALVYA – AI Career Mentor (Hackathon Demo)

EKALVYA is an AI-driven personalized career guidance system that helps students become job-ready by assessing skills, identifying gaps, and generating personalized learning roadmaps aligned with real IT job roles.

EKALVYA doesn’t just guide — it builds careers.

🎯 Problem

Students often graduate without clear direction due to:

Generic learning platforms

Late skill-gap discovery

No continuous feedback or progress tracking

💡 Solution

EKALVYA uses a multi-agent AI architecture to provide:

Personalized onboarding

Adaptive career readiness assessment

Role-based learning roadmaps

Curated learning resources

Progress & motivation tracking

🧠 AI Agents

Persona Profiler

Adaptive Evaluation

Curriculum Designer

Resource Curator

Industry Research

Progress Coach

🛠 Tech Stack

Backend: FastAPI, Python, SQLAlchemy, SQLite
Frontend: HTML, CSS, JavaScript
Architecture: Modular API + AI service engines

▶️ How to Run
Backend
cd ekalvya-backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload


Swagger:

http://127.0.0.1:8000/docs

Frontend

Open:

ekalvya-frontend/index.html

🧪 Demo Flow

Create Profile (Name + Email)

Check Readiness

Generate Roadmap

View Resources

Update Progress

(All powered by live backend APIs)

🔗 Key APIs

/onboarding/stage-1

/readiness/{student_id}

/roadmap/{student_id}

/resources/{student_id}

/progress/{student_id}
