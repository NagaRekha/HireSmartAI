from fastapi import FastAPI, UploadFile, File, Form
import shutil
import os

from parsers.resume_parser import extract_text

from services.ai_extractor import extract_resume_details
from services.jd_extractor import extract_jd_details
from services.experience_calculator import calculate_experience
from services.career_gap import calculate_career_gap
from services.match_engine import compare_skills
from services.score_engine import calculate_score
from services.relevant_experience import calculate_relevant_experience
from services.json_cache import save_resume, save_jd

app = FastAPI()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "HireSmart AI Backend is Running 🚀"}


@app.post("/analyze-resume")
async def analyze_resume(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text(file_path)

    resume = extract_resume_details(resume_text)

    save_resume(resume)

    experience = calculate_experience(resume["companies"])
    career_gap = calculate_career_gap(resume["companies"])

    resume["experience"] = experience
    resume["career_gap"] = career_gap

    return resume


@app.post("/analyze-jd")
async def analyze_jd(jd_text: str = Form(...)):

    jd = extract_jd_details(jd_text)

    save_jd(jd)

    return jd


@app.post("/compare")
async def compare_resume_jd(
    file: UploadFile = File(...),
    jd_text: str = Form(...)
):

    try:

        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Resume
        resume_text = extract_text(file_path)
        resume = extract_resume_details(resume_text)
        save_resume(resume)

        # JD
        jd = extract_jd_details(jd_text)
        save_jd(jd)

        # Experience
        experience = calculate_experience(
            resume["companies"]
        )

        # Career Gap
        career_gap = calculate_career_gap(
            resume["companies"]
        )

        # Relevant Experience
        relevant_experience = calculate_relevant_experience(
            resume["companies"],
            jd["mandatory_skills"]
        )

        # Skill Match
        skill_match = compare_skills(
            resume["skills"],
            jd["mandatory_skills"]
        )

        # Score
        score = calculate_score(
            experience,
            skill_match,
            career_gap,
            jd
        )

        return {

            "candidate": {

                "name": resume["candidate_name"],
                "email": resume["email"],
                "phone": resume["phone"],
                "location": resume["location"]

            },

            "experience": {

                "total_experience": experience["total_experience"],
                "relevant_experience": relevant_experience["relevant_experience"],
                "career_gap_months": career_gap["total_gap_months"],
                "companies": resume["companies"]

            },

            "skills": {

                "candidate_strong_skills": skill_match["candidate_strong_skills"],

                "jd_skills_found": skill_match["jd_skills_found"],

                "critical_skills_missing": skill_match["critical_skills_missing"]

            },

            "score": score

        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}