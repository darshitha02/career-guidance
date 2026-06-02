
from typing import List

PERSONALITY_TYPES = {
    "INTJ": {"careers": ["Data Scientist", "Software Developer", "Cybersecurity Engineer"], "traits": "Logician"},
    "INTP": {"careers": ["AI/ML Engineer", "Data Scientist", "Software Developer"], "traits": "Logician"},
    "ENTJ": {"careers": ["Cloud Engineer", "Software Developer", "Cybersecurity Engineer"], "traits": "Commander"},
    "ENTP": {"careers": ["AI/ML Engineer", "Software Developer", "Web Developer"], "traits": "Visionary"},
    "INFJ": {"careers": ["Web Developer", "Software Developer"], "traits": "Counselor"},
    "INFP": {"careers": ["Web Developer", "Software Developer"], "traits": "Healer"},
    "ENFJ": {"careers": ["Cloud Engineer", "Software Developer"], "traits": "Teacher"},
    "ENFP": {"careers": ["Web Developer", "Software Developer"], "traits": "Campaigner"},
    "ISTJ": {"careers": ["Cybersecurity Engineer", "Cloud Engineer"], "traits": "Logistician"},
    "ISFJ": {"careers": ["Software Developer", "Web Developer"], "traits": "Defender"},
    "ESTJ": {"careers": ["Cloud Engineer", "Cybersecurity Engineer"], "traits": "Executive"},
    "ESFJ": {"careers": ["Web Developer", "Software Developer"], "traits": "Consul"},
    "ISTP": {"careers": ["Cybersecurity Engineer", "Software Developer"], "traits": "Craftsman"},
    "ISFP": {"careers": ["Web Developer", "Software Developer"], "traits": "Adventurer"},
    "ESTP": {"careers": ["Cloud Engineer", "Software Developer"], "traits": "Entrepreneur"},
    "ESFP": {"careers": ["Web Developer", "Software Developer"], "traits": "Entertainer"},
}


def analyze_personality(traits: str):

    traits_upper = traits.strip().upper() if traits else ""

    if traits_upper in PERSONALITY_TYPES:
        info = PERSONALITY_TYPES[traits_upper]
        return {
            "personality_type": traits_upper,
            "personality_name": info["traits"],
            "suitable_careers": info["careers"],
            "description": f"Personality type {traits_upper} ({info['traits']}) is well-suited for careers requiring strong analytical and problem-solving skills.",
        }

    return {
        "personality_type": traits_upper or "Unknown",
        "error": "Invalid personality type. Please use MBTI format (e.g., INTJ, ENFP).",
    }
