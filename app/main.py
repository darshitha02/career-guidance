from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from . import ai_career_prediction, personality_analyzer, career_roadmap
from . import resume_analyzer, skill_gap_analyzer, chatbot
from . import auth
from .auth import get_current_user
from . import models
from .database import Base, engine
from . import schemas


app = FastAPI(title="AI Career Guidance API")

# Allow frontend running on same host/port during development
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


# Mount frontend static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.on_event("startup")
def startup_event():
	# create database tables if they don't exist
	Base.metadata.create_all(bind=engine)


@app.get("/", include_in_schema=False)
def read_index():
	return FileResponse("frontend/index.html")


# Include authentication router (signup/login/otp)
app.include_router(auth.router)


# ---------- AI Feature Endpoints ---------- #


@app.post("/predict-career", dependencies=[Depends(get_current_user)])
def predict_career(payload: schemas.CareerPredictionIn):
	results = ai_career_prediction.predict_career(
		skills=payload.skills or [],
		interests=payload.interests or [],
		academic=payload.academic or "",
		gpa=payload.gpa or 0.0,
	)

	return {"predictions": results}


@app.post("/analyze-personality", dependencies=[Depends(get_current_user)])
def analyze_personality(payload: schemas.PersonalityAnalysisIn):
	return personality_analyzer.analyze_personality(payload.personality_type)


@app.post("/career-roadmap", dependencies=[Depends(get_current_user)])
def get_roadmap(payload: schemas.CareerRoadmapIn):
	return career_roadmap.generate_roadmap(payload.career)


@app.post("/analyze-resume", dependencies=[Depends(get_current_user)])
def analyze_resume(payload: schemas.ResumeAnalysisIn):
	return resume_analyzer.analyze_resume(payload.resume_text)


@app.post("/skill-gap", dependencies=[Depends(get_current_user)])
def analyze_skill_gap(payload: schemas.SkillGapIn):
	return skill_gap_analyzer.analyze_skill_gap(payload.current_skills, payload.target_career)


@app.post("/mentor", dependencies=[Depends(get_current_user)])
def mentor_chat(payload: schemas.MentorQuestionIn):
	return chatbot.ask_mentor(payload.question)


# Simple profile persistence endpoints
@app.post("/profiles", dependencies=[Depends(get_current_user)])
def save_profile(profile: schemas.ProfileIn):
	from .database import SessionLocal
	db = SessionLocal()
	try:
		p = models.Profile(
			name=profile.name,
			email=profile.email,
			academic=profile.academic,
			skills=", ".join(profile.skills) if profile.skills else "",
			interests=", ".join(profile.interests) if profile.interests else "",
			personality=profile.personality,
		)
		db.add(p)
		db.commit()
		db.refresh(p)
		return {"message": "Profile saved", "id": p.id}
	finally:
		db.close()


@app.get("/profiles/{profile_id}", dependencies=[Depends(get_current_user)])
def get_profile(profile_id: int):
	from .database import SessionLocal
	db = SessionLocal()
	try:
		p = db.query(models.Profile).filter(models.Profile.id == profile_id).first()
		if not p:
			raise HTTPException(status_code=404, detail="Profile not found")
		return {
			"id": p.id,
			"name": p.name,
			"email": p.email,
			"academic": p.academic,
			"skills": p.skills.split(", ") if p.skills else [],
			"interests": p.interests.split(", ") if p.interests else [],
			"personality": p.personality,
		}
	finally:
		db.close()

