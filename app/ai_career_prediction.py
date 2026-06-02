"""
Enhanced AI-based career prediction using scoring model.
"""
from typing import List
import math

CAREER_PROFILES = [
    {
        "name": "Software Developer",
        "keywords": ["programming", "coding", "algorithms", "backend", "frontend", "web", "javascript", "python"],
        "skills": ["Python", "JavaScript", "Git", "SQL", "REST APIs"],
        "salary_range": "80k-150k",
        "growth": 0.15,
    },
    {
        "name": "Data Scientist",
        "keywords": ["data", "statistics", "ml", "machine learning", "analysis", "pandas", "numpy"],
        "skills": ["Python", "Pandas", "Scikit-learn", "SQL", "Tableau"],
        "salary_range": "90k-180k",
        "growth": 0.22,
    },
    {
        "name": "Cybersecurity Engineer",
        "keywords": ["security", "cyber", "network", "cryptography", "pentest", "penetration"],
        "skills": ["Networking", "Linux", "Firewalls", "Security Protocols", "Python"],
        "salary_range": "100k-160k",
        "growth": 0.25,
    },
    {
        "name": "Cloud Engineer",
        "keywords": ["cloud", "aws", "azure", "gcp", "devops", "docker", "kubernetes"],
        "skills": ["AWS/GCP/Azure", "Docker", "Terraform", "CI/CD", "Linux"],
        "salary_range": "95k-170k",
        "growth": 0.28,
    },
    {
        "name": "AI/ML Engineer",
        "keywords": ["ai", "ml", "deep learning", "neural networks", "tensorflow", "pytorch"],
        "skills": ["Python", "TensorFlow", "PyTorch", "Statistics", "Advanced Math"],
        "salary_range": "120k-200k",
        "growth": 0.35,
    },
    {
        "name": "Web Developer",
        "keywords": ["web", "frontend", "react", "vue", "angular", "css", "html"],
        "skills": ["JavaScript", "React/Vue", "CSS", "HTML", "REST APIs"],
        "salary_range": "70k-130k",
        "growth": 0.12,
    },
]


def predict_career(skills: List[str], interests: List[str], academic: str = "", gpa: float = 0.0):
    """
    Predict best career matches with scoring model.
    Returns careers ranked by score.
    """
    skills_l = [s.lower() for s in skills or []]
    interests_l = [i.lower() for i in interests or []]
    academic_l = academic.lower() if academic else ""

    results = []
    for career in CAREER_PROFILES:
        score = 0.0

        # Skill matching (40%)
        skill_match = sum(1 for s in skills_l if any(kw in s for kw in career["keywords"]))
        skill_weight = min(1.0, skill_match / len(career["skills"])) * 0.4

        # Interest matching (40%)
        interest_match = sum(1 for i in interests_l if any(kw in i for kw in career["keywords"]))
        interest_weight = min(1.0, interest_match / max(1, len(interests_l))) * 0.4 if interests_l else 0

        # Academic alignment (20%)
        academic_weight = 0.0
        if academic_l:
            if any(kw in academic_l for kw in ["engineering", "computer science", "computer", "it"]):
                academic_weight = 0.2
            elif any(kw in academic_l for kw in ["math", "statistics", "physics"]):
                academic_weight = 0.15

        score = skill_weight + interest_weight + academic_weight

        if score > 0:
            results.append({
                "career": career["name"],
                "score": round(score, 3),
                "skills": career["skills"],
                "salary_range": career["salary_range"],
                "growth_rate": f"{career['growth']*100:.1f}%",
            })

    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:5]  # Top 5
