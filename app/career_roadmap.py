"""
Career roadmap generator - creates step-by-step learning and career progression plans.
"""
from typing import List

ROADMAPS = {
    "Software Developer": [
        {"year": "Year 1", "focus": "Fundamentals", "tasks": ["Learn Python/JavaScript", "Master Git/Version Control", "Build CLI projects"]},
        {"year": "Year 2", "focus": "Web Development", "tasks": ["Learn HTML/CSS", "Build full-stack apps", "Learn databases (SQL)"]},
        {"year": "Year 3", "focus": "Advanced", "tasks": ["Master REST APIs", "Learn frameworks (Django/Node.js)", "Deploy to cloud"]},
        {"year": "Year 4+", "focus": "Specialization", "tasks": ["Choose backend/frontend path", "Contribute to open-source", "System design patterns"]},
    ],
    "Data Scientist": [
        {"year": "Year 1", "focus": "Math & Python", "tasks": ["Master Python", "Learn Statistics", "Explore Pandas & NumPy"]},
        {"year": "Year 2", "focus": "ML Foundations", "tasks": ["Scikit-learn projects", "Kaggle competitions", "Learn SQL for data"]},
        {"year": "Year 3", "focus": "Advanced ML", "tasks": ["Deep Learning (TensorFlow/PyTorch)", "Feature Engineering", "Model Deployment"]},
        {"year": "Year 4+", "focus": "Specialization", "tasks": ["NLP or Computer Vision path", "Research papers", "Lead ML projects"]},
    ],
    "Cybersecurity Engineer": [
        {"year": "Year 1", "focus": "Networking Basics", "tasks": ["Learn OSI Model", "Network protocols", "Linux/Windows admin"]},
        {"year": "Year 2", "focus": "Security Fundamentals", "tasks": ["Cryptography", "Firewalls", "Intrusion detection"]},
        {"year": "Year 3", "focus": "Advanced Security", "tasks": ["Penetration testing", "Threat analysis", "Security architecture"]},
        {"year": "Year 4+", "focus": "Specialization", "tasks": ["CISSP certification", "Red/Blue team", "Lead security initiatives"]},
    ],
    "Cloud Engineer": [
        {"year": "Year 1", "focus": "Cloud Basics", "tasks": ["Learn AWS/GCP/Azure fundamentals", "Networking", "Storage basics"]},
        {"year": "Year 2", "focus": "DevOps", "tasks": ["Docker & Kubernetes", "CI/CD pipelines", "Infrastructure as Code"]},
        {"year": "Year 3", "focus": "Advanced", "tasks": ["Serverless architectures", "Microservices", "Cloud security"]},
        {"year": "Year 4+", "focus": "Leadership", "tasks": ["Multi-cloud strategies", "Cost optimization", "Solutions architecture"]},
    ],
    "AI/ML Engineer": [
        {"year": "Year 1", "focus": "Math & AI Basics", "tasks": ["Advanced Python", "Linear Algebra", "Probability"]},
        {"year": "Year 2", "focus": "ML Techniques", "tasks": ["Supervised/Unsupervised Learning", "Feature engineering", "Model evaluation"]},
        {"year": "Year 3", "focus": "Deep Learning", "tasks": ["Neural Networks", "CNNs/RNNs", "Transformers"]},
        {"year": "Year 4+", "focus": "Research & Innovation", "tasks": ["Publish papers", "Cutting-edge techniques", "Lead AI initiatives"]},
    ],
    "Web Developer": [
        {"year": "Year 1", "focus": "Frontend Basics", "tasks": ["HTML/CSS mastery", "JavaScript fundamentals", "Responsive design"]},
        {"year": "Year 2", "focus": "Frameworks", "tasks": ["React/Vue/Angular", "State management", "REST APIs"]},
        {"year": "Year 3", "focus": "Full-Stack", "tasks": ["Backend (Node.js/Python)", "Databases", "Authentication"]},
        {"year": "Year 4+", "focus": "Specialization", "tasks": ["Performance optimization", "WebAssembly", "Lead projects"]},
    ],
}


def generate_roadmap(career: str):
    """
    Generate a career roadmap for a given career path.
    """
    if career in ROADMAPS:
        return {
            "career": career,
            "roadmap": ROADMAPS[career],
            "total_years": 4,
            "description": f"4-year roadmap to become a {career}.",
        }

    return {
        "career": career,
        "error": f"Roadmap not found for {career}. Available careers: {list(ROADMAPS.keys())}",
    }
