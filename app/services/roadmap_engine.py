def generate_roadmap(profile, readiness_result):
    weekly_hours = profile.weekly_time_commitment or 10
    missing_skills = readiness_result["missing_skills"]

    roadmap = []

    # Phase 1: Foundation
    roadmap.append({
        "phase": "Phase 1 – Foundations",
        "duration_weeks": 6,
        "focus": ["Programming Basics", "Core Concepts"],
        "outcome": "Strong fundamentals",
    })

    # Phase 2: Core Skills
    roadmap.append({
        "phase": "Phase 2 – Core Skills",
        "duration_weeks": 7,
        "focus": missing_skills or ["Role-specific skills"],
        "outcome": "Job-relevant skill coverage",
    })

    # Phase 3: Projects
    roadmap.append({
        "phase": "Phase 3 – Projects",
        "duration_weeks": 7,
        "focus": ["Hands-on Projects", "GitHub Portfolio"],
        "outcome": "Real-world experience",
    })

    # Phase 4: Interview Prep
    roadmap.append({
        "phase": "Phase 4 – Interview & Placement",
        "duration_weeks": 6,
        "focus": ["DSA", "Mock Interviews", "Resume"],
        "outcome": "Placement readiness",
    })

    return {
        "target_role": profile.target_role,
        "weekly_hours": weekly_hours,
        "total_duration_weeks": 26,
        "roadmap": roadmap
    }
