"""
Simple chatbot mentor - answers career-related questions.
"""

MENTOR_QA = {
    "how to start a career in tech": "Start by learning a programming language (Python recommended), build small projects, practice on platforms like LeetCode/HackerRank, and contribute to open-source projects.",
    "best programming language for beginners": "Python is highly recommended for beginners due to its simple syntax and versatility. JavaScript is also great for web development.",
    "how long does it take to become a data scientist": "Typically 2-4 years with focused learning. Start with statistics, Python, and machine learning libraries. Build portfolio projects.",
    "is cybersecurity a good career": "Yes, cybersecurity is in high demand with excellent growth prospects and competitive salaries. Requires networking knowledge, security concepts, and hands-on skills.",
    "how to get a job in cloud engineering": "Learn AWS/Azure/GCP fundamentals, get certified (AWS Solutions Architect), learn Docker/Kubernetes, and build cloud projects.",
    "what skills do i need for web development": "JavaScript, HTML/CSS, React/Vue frameworks, REST APIs, databases (SQL), and Git. Consider full-stack development.",
    "should i get certifications": "Yes, certifications like AWS Solutions Architect, Kubernetes CKA, CompTIA Security+, or Google Cloud are valuable for career growth and credibility.",
    "how to balance work and learning": "Dedicate 1-2 hours daily to learning, join online communities, take courses, and apply knowledge in projects. Consistency matters more than intensity.",
    "what is the highest paying tech career": "AI/ML Engineer, Cloud Solutions Architect, and Cybersecurity Engineer are among the highest-paying roles with salaries 120k-200k+.",
    "how to transition to tech from non-tech background": "Start with fundamentals (bootcamp or online courses), build portfolio projects, network in tech communities, and apply for entry-level or internship roles.",
}


def ask_mentor(question: str):
    """
    Answer career-related questions with simple keyword matching.
    """
    question_lower = question.lower().strip()

    # Try exact match or partial match
    for qa_key, answer in MENTOR_QA.items():
        if qa_key in question_lower:
            return {"question": question, "answer": answer, "type": "direct"}

    # Fuzzy match on keywords
    keywords = question_lower.split()
    best_match = None
    best_score = 0

    for qa_key in MENTOR_QA.keys():
        score = sum(1 for kw in keywords if kw in qa_key)
        if score > best_score:
            best_score = score
            best_match = qa_key

    if best_match and best_score > 0:
        return {"question": question, "answer": MENTOR_QA[best_match], "type": "fuzzy_match"}

    # Default response
    return {
        "question": question,
        "answer": "I'm still learning! Try asking about: career paths, programming languages, certifications, salary ranges, or career transitions.",
        "type": "default",
        "suggestions": list(MENTOR_QA.keys())[:5],
    }
