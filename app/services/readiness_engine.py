from app.services.role_requirements import ROLE_REQUIREMENTS

def evaluate_readiness(profile):
    role = profile.target_role
    requirements = ROLE_REQUIREMENTS.get(role)

    if not requirements:
        return {"error": "Role not supported"}

    score = 100
    missing_skills = []

    # Known languages
    known = set(profile.known_languages or [])
    required = set(requirements.get("languages", []))
    missing_langs = required - known

    if missing_langs:
        score -= len(missing_langs) * 10
        missing_skills.extend(list(missing_langs))

    # Projects
    projects_done = len(profile.projects_built or [])
    if projects_done < requirements["projects_required"]:
        score -= 20
        missing_skills.append("More Projects")

    # Confidence
    if profile.confidence_level < requirements["confidence_level"]:
        score -= 10
        missing_skills.append("Confidence")

    score = max(score, 0)

    return {
        "target_role": role,
        "readiness_score": score,
        "missing_skills": missing_skills,
        "recommendation": "Ready" if score >= 75 else "Needs Upskilling"
    }
