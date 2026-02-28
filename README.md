# Smart Resume Scanner 🚀

An AI-powered Resume Analyzer that evaluates how well a resume matches a given job description using Natural Language Processing (NLP) techniques.  
This project demonstrates an end-to-end machine learning application — from document processing and model logic to API development and an interactive user interface.

---

## 📌 Project Overview

Recruiters often rely on Applicant Tracking Systems (ATS) to filter resumes based on relevance to job descriptions.  
This project simulates a simplified ATS by:

- Extracting text from uploaded PDF resumes
- Comparing resumes with job descriptions using NLP
- Identifying matched and missing skills
- Generating a match score with visual feedback
- Providing improvement recommendations

The goal was to build not just an ML model, but a **complete usable system** integrating backend, ML logic, and frontend interaction.

---

## ✨ Features

✅ Resume PDF parsing and text extraction  
✅ TF-IDF based similarity scoring  
✅ Skill extraction and comparison  
✅ Match score visualization with animated UI  
✅ Intelligent recommendations for improvement  
✅ FastAPI backend with REST API endpoints  
✅ Interactive frontend with real-time results  

---

## 🧠 How It Works

1. User uploads a resume and enters a job description.
2. The backend extracts text from the PDF using PyPDF2.
3. Text is converted into numerical vectors using TF-IDF.
4. Cosine similarity calculates how closely the resume matches the job description.
5. Skills are extracted and compared to identify matched and missing skills.
6. A final match score is generated and displayed through an interactive dashboard.

---

## 🏗️ Tech Stack

### Backend
- Python
- FastAPI
- Scikit-learn
- PyPDF2

### Machine Learning / NLP
- TF-IDF Vectorization
- Cosine Similarity
- Keyword-based Skill Extraction

### Frontend
- HTML
- JavaScript
- Tailwind CSS

---

## 📂 Project Structure

```bash
smart-resume-scanner/
│
├── app/
│   ├── main.py              # FastAPI routes & API logic
│   ├── resume_parser.py     # PDF text extraction
│   ├── similarity.py        # NLP similarity scoring
│   └── skill_extractor.py   # Skill matching logic
│
├── frontend/
│   └── index.html           # User interface
│
├── requirements.txt
└── README.md
```
