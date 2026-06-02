"""
Skill gap analyzer - compares current skills with target career requirements.
"""
from typing import List

CAREER_REQUIREMENTS = {
    "Software Developer": ["Python", "JavaScript", "Git", "SQL", "REST APIs", "HTML/CSS"],
    "Data Scientist": ["Python", "Pandas", "Scikit-learn", "SQL", "Statistics", "Tableau"],
    "Cybersecurity Engineer": ["Networking", "Linux", "Firewalls", "Cryptography", "Python"],
    "Cloud Engineer": ["AWS/GCP/Azure", "Docker", "Terraform", "Linux", "CI/CD"],
    "AI/ML Engineer": ["Python", "TensorFlow/PyTorch", "Statistics", "Linear Algebra", "Deep Learning"],
    "Web Developer": ["JavaScript", "React/Vue", "CSS/HTML", "REST APIs", "Databases"],
}


def analyze_skill_gap(current_skills: List[str], target_career: str):
    """
    Analyze skill gaps between current skills and target career requirements.
    """
    if target_career not in CAREER_REQUIREMENTS:
        return {
            "error": f"Career '{target_career}' not found. Available: {list(CAREER_REQUIREMENTS.keys())}",
        }

    required = CAREER_REQUIREMENTS[target_career]
    current_lower = [s.lower() for s in current_skills or []]

    # Find matching skills
    matched = []
    for req in required:
        if any(req.lower() in c for c in current_lower) or any(c in req.lower() for c in current_lower):
            matched.append(req)

    # Find gap skills
    gap = [r for r in required if r not in matched]

    gap_percentage = (len(gap) / len(required)) * 100 if required else 0
    readiness = 100 - gap_percentage

    return {
        "target_career": target_career,
        "current_skills": current_skills or [],
        "required_skills": required,
        "matched_skills": matched,
        "gap_skills": gap,
        "skills_count": {"have": len(matched), "need": len(gap), "total": len(required)},
        "readiness_percentage": round(readiness, 1),
        "action_items": [f"Learn {skill}" for skill in gap[:3]] if gap else ["You have all required skills!"],
    }
