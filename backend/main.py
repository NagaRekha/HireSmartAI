from services.score_engine import calculate_score
from services.match_engine import compare_skills
from services.jd_extractor import extract_jd_details
from fastapi import Form
from fastapi import FastAPI, UploadFile, File
import shutil
import os
import time

from parsers.resume_parser import extract_text
from services.ai_extractor import extract_resume_details
from services.experience_calculator import calculate_experience
from services.career_gap import calculate_career_gap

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

    text = extract_text(file_path)

    ai_result = extract_resume_details(text)

    experience = calculate_experience(
        ai_result["companies"]
        
    )
    career_gap = calculate_career_gap(
    ai_result["companies"]
    )

    ai_result["experience"] = experience
    ai_result["career_gap"] = career_gap

    return ai_result
@app.post("/analyze-jd")
async def analyze_jd(jd_text: str = Form(...)):

    jd_result = extract_jd_details(jd_text)

    return jd_result
@app.post("/compare")
async def compare_resume_jd(
    file: UploadFile = File(...),
    jd_text: str = Form(...)
):

    try:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        resume_text = extract_text(file_path)
        print("✅ Resume text extracted")

        resume = extract_resume_details(resume_text)
        print("Resume Result:")
        print(resume)

        jd = extract_jd_details(jd_text)
        print("JD Result:")
        print(jd)

        experience = calculate_experience(
            resume["companies"]
        )
        print("✅ Experience calculated")

        career_gap = calculate_career_gap(
            resume["companies"]
        )
        print("✅ Career gap calculated")

        skill_match = compare_skills(
            resume["skills"],
            jd["mandatory_skills"]
        )
        score = calculate_score(
            experience,
            skill_match,
            career_gap,
            jd
        )
        print("✅ Skill match completed")

        return {
            "candidate": resume,
            "jd": jd,
            "experience": experience,
            "career_gap": career_gap,
            "skill_match": skill_match,
            "score": score
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}