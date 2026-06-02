from pydantic import BaseModel
from typing import List, Optional

class ProfileIn(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    academic: Optional[str] = None
    skills: Optional[List[str]] = []
    interests: Optional[List[str]] = []
    personality: Optional[str] = None

class Recommendation(BaseModel):
    career: str
    required_skills: List[str]
    recommended_courses: List[str]
    confidence: float

class RecommendOut(BaseModel):
    recommendations: List[Recommendation]


class CareerPredictionIn(BaseModel):
    skills: Optional[List[str]] = []
    interests: Optional[List[str]] = []
    academic: Optional[str] = None
    gpa: Optional[float] = 0.0


class CareerPredictionOut(BaseModel):
    career: str
    score: float
    skills: List[str]
    salary_range: str
    growth_rate: str


class PersonalityAnalysisIn(BaseModel):
    personality_type: str


class PersonalityAnalysisOut(BaseModel):
    personality_type: str
    personality_name: Optional[str] = None
    suitable_careers: Optional[List[str]] = []
    description: Optional[str] = None
    error: Optional[str] = None


class CareerRoadmapIn(BaseModel):
    career: str


class ResumeAnalysisIn(BaseModel):
    resume_text: str


class SkillGapIn(BaseModel):
    current_skills: List[str]
    target_career: str


class MentorQuestionIn(BaseModel):
    question: str
