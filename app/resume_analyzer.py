import re
from typing import List

SKILL_KEYWORDS = [
    "python", "javascript", "java", "c++", "c#", "sql", "html", "css",
    "react", "vue", "angular", "django", "flask", "node.js", "express",
    "aws", "azure", "gcp", "docker", "kubernetes", "git",
    "machine learning", "data analysis", "nlp", "tensorflow", "pytorch",
    "linux", "networking", "cybersecurity", "penetration testing",
    "agile", "scrum", "devops", "ci/cd", "rest api", "json", "xml",
]


def analyze_resume(resume_text: str):
    """
    Analyze resume text and extract skills, experience, and suggestions.
    """
    resume_lower = resume_text.lower()

    # Extract skills
    found_skills = []
    for skill in SKILL_KEYWORDS:
        if skill in resume_lower:
            found_skills.append(skill.title())

    # Count years of experience (heuristic)
    experience_match = re.search(r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?experience', resume_lower)
    years_exp = int(experience_match.group(1)) if experience_match else 0

    # Extract email
    email_match = re.search(r'[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}', resume_lower)
    email = email_match.group(0) if email_match else "Not found"

    # Suggestions
    suggestions = []
    if len(found_skills) < 5:
        suggestions.append("Add more technical skills to your resume.")
    if years_exp == 0:
        suggestions.append("Clearly mention your years of experience.")
    if "project" not in resume_lower:
        suggestions.append("Add a projects section showcasing your work.")
    if "certification" not in resume_lower and "certified" not in resume_lower:
        suggestions.append("Consider adding relevant certifications.")
    if len(found_skills) == 0:
        suggestions.append("Add relevant technical skills and tools you've worked with.")

    return {
        "skills_found": found_skills,
        "unique_skills": len(set(found_skills)),
        "estimated_experience": f"{years_exp} years",
        "email": email,
        "suggestions": suggestions if suggestions else ["Your resume looks good!"],
        "resume_score": min(100, 20 + len(set(found_skills)) * 10 + years_exp * 5),
    }
