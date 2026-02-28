# app/skill_extractor.py

SKILLS_DB = [
    "python",
    "java",
    "c++",
    "machine learning",
    "deep learning",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "fastapi",
    "flask",
    "django",
    "rest api",
    "docker",
    "aws",
    "postgresql",
    "mysql",
    "linux",
    "git"
]


def extract_skills(text: str):
    """
    Returns skills found in given text.
    """
    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))


def compare_skills(resume_text: str, job_description: str):
    """
    Compare resume and job description skills.
    """
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    matched = list(set(resume_skills) & set(jd_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    return matched, missing

def skill_match_score(resume_text: str, job_description: str) -> float:
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    if len(jd_skills) == 0:
        return 0.0

    matched = set(resume_skills) & set(jd_skills)

    return len(matched) / len(jd_skills)