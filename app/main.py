from fastapi import FastAPI, UploadFile, File, Form
from app.resume_parser import extract_text_from_pdf
from app.similarity import calculate_similarity
from app.skill_extractor import compare_skills
from app.skill_extractor import compare_skills, skill_match_score
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():
    return {"message": "Resume Scanner API running"}


@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    contents = await file.read()

    # extract resume text
    resume_text = extract_text_from_pdf(contents)

    # similarity score
    # similarity score
    similarity_score = calculate_similarity(resume_text, job_description)

    # skill comparison
    matched_skills, missing_skills = compare_skills(
        resume_text,
        job_description
    )

    # skill score
    skills_score = skill_match_score(resume_text, job_description)

    # SMART FINAL SCORE
    final_score = (0.7 * similarity_score) + (0.3 * skills_score)

        # skill comparison
    matched_skills, missing_skills = compare_skills(
            resume_text,
            job_description
        )

    return {
        "status": "success",
        "match_score": round(final_score * 100, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }