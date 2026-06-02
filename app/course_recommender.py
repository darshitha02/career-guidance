COURSES = {
    "Data Scientist": [
        "Machine Learning by Andrew Ng",
        "Python for Data Science",
        "Deep Learning Specialization"
    ],

    "Web Developer": [
        "JavaScript Mastery",
        "React Complete Guide",
        "Full Stack Web Development"
    ],

    "Cloud Engineer": [
        "AWS Cloud Practitioner",
        "Docker & Kubernetes",
        "DevOps Bootcamp"
    ]
}


def recommend_courses(career):

    return {
        "career": career,
        "courses": COURSES.get(career, [])
    }