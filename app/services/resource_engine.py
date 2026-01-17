from app.services.resource_database import RESOURCE_DB

def recommend_resources(missing_skills, learning_style=None):
    recommendations = []

    for skill in missing_skills:
        resources = RESOURCE_DB.get(skill)
        if resources:
            recommendations.append({
                "skill": skill,
                "recommended_resources": resources
            })

    return recommendations
