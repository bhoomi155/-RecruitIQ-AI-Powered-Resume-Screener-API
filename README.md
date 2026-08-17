# 🧠 RecruitIQ — AI-Powered Resume Screener API

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

> Upload candidate resumes and get instant AI-powered scores, skill extraction, experience analysis, and ranked comparisons through a clean REST API with a live analytics dashboard.

---

## 🚀 Demo

![RecruitIQ Dashboard](https://i.imgur.com/placeholder.png)
> *Dark-themed analytics dashboard with real-time score distribution, top skills, and education breakdown.*

---

## ✨ Overview

RecruitIQ analyzes a candidate's resume against a job description, extracts skills, experience, and education, computes a match score, highlights skill gaps, and produces a Strong / Good / Low Match recommendation.

The workflow is straightforward:

Upload Resume → Extract Text → Analyze Skills → Compare With Job Description → Calculate Match Score → Identify Skill Gaps → Generate Recommendation

---

## ✅ Features

- 📄 **Resume Upload & Screening** — upload `.txt`, `.md`, PDF, or DOCX resumes and receive an instant AI score from 0–100
- 🧠 **Skill Extraction** — automatically identifies and ranks technical and soft skills
- 📊 **Analytics Dashboard** — visual breakdown of score distribution, top skills, and education levels
- 🔍 **Resume Comparison** — compare two candidates side by side through the API
- 🗂️ **Job Description Matching** — match a resume against a job description and score the alignment
- 📋 **Full CRUD API** — create, read, and delete screened resume records
- 📖 **Swagger Docs** — interactive API documentation available at `/docs`

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI (Python) |
| NLP / Scoring | Regex-based skill extraction + scikit-learn (TF-IDF, cosine similarity) |
| Database | SQLite |
| Parsing | `pdfplumber` (PDF), `python-docx` (DOCX), text extraction |
| Frontend | HTML, CSS, JavaScript |
| Server | Uvicorn (ASGI) |
| API Docs | Swagger UI / OpenAPI 3.1 |

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/recruitiq.git
cd recruitiq

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn main:app --reload
```

Then open your browser at:
- 🌐 **Dashboard** → http://127.0.0.1:8000
- 📖 **API Docs** → http://127.0.0.1:8000/docs

The SQLite database file (`recruitiq.db`) is created automatically on first run.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Analytics dashboard |
| `POST` | `/api/analyze` | Upload resume + job description, get results |
| `POST` | `/api/resumes/upload` | Upload and screen a resume |
| `GET` | `/api/resumes` | Get all screened resumes |
| `GET` | `/api/resumes/{resume_id}` | Get a specific resume by ID |
| `DELETE` | `/api/resumes/{resume_id}` | Delete a resume |
| `GET` | `/api/analytics` | Get aggregate analytics |
| `GET` | `/api/resumes/compare/{id1}/{id2}` | Compare two resumes |
| `GET` | `/api/history` | List past analyses (most recent first) |
| `DELETE` | `/api/history` | Clear scan history |
| `GET` | `/api/health` | Health check |

---

## 📊 How Matching Works

1. **Skill extraction** — a curated taxonomy of roughly 150 skills across programming languages, frameworks, databases, cloud/DevOps, data science, tools, and soft skills is matched against both the resume and job description text using word-boundary-aware regex.
2. **Skill coverage score** — the percentage of job-description skills also found in the resume.
3. **Context similarity score** — TF-IDF vectorization + cosine similarity between the full resume text and job description text, capturing broader contextual overlap beyond the fixed skill list.
4. **Match score** — a weighted blend: `0.65 × skill coverage + 0.35 × context similarity`.
5. **Recommendation**:
   - **Strong Candidate** — match score ≥ 75
   - **Good Candidate** — match score 50–74
   - **Low Match** — match score < 50

Additionally, the engine extracts stated years of experience and education level (for example, Bachelor's, Master's, or PhD) from the resume text.

---

## 🖥️ UI / Dashboard

The frontend is a light, compact SaaS dashboard with a navigation bar, KPI cards, skill badges, resume-health bars, AI coach tips, and interview prep built using plain HTML, CSS, and JavaScript with no framework or build step.

The interface includes:

- **Dashboard / Analyze** — sticky nav, side-by-side resume upload + job description cards, an "Analyze Resume" button, and a detailed results view
- **ATS / Skill Match / JD Match / Experience** KPI cards
- **Matched / missing / extra skill badges**
- **Resume Health bar chart**
- **AI Resume Coach panel**
- **Before / after resume-improvement sample**
- **Auto-generated interview questions**
- **Download Analysis Report** button exporting a `.txt` summary
- **History** — sortable, searchable table backed by `GET /api/history` and `DELETE /api/history`

A few widgets are derived client-side from the real API response rather than being hardcoded, including experience percentage, resume-health metrics, AI tips, and interview questions.

---

## 🗂️ Project Structure

```text
recruitiq/
├── main.py              # FastAPI app, routes, DB logic
├── nlp_engine.py        # Skill extraction, scoring, recommendation logic
├── parser.py            # PDF/DOCX/TXT text extraction
├── database.py          # SQLite persistence
├── skills_data.py       # Master skills taxonomy
├── requirements.txt     # Python dependencies
├── resumes.db           # SQLite database (auto-created)
└── static/
    ├── index.html       # Analytics dashboard frontend
    ├── style.css        # Dashboard styling
    └── script.js        # Client-side logic and UI behavior
```

---

## 🔧 Extending It

- Replace the fixed skill taxonomy with a spaCy NER model or LLM-based extractor for more flexible skill detection
- Add authentication and recruiter-specific workspaces
- Support batch uploads across multiple resumes against one job description, ranked by match score
- Export results as PDF or CSV reports

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first so the direction can be discussed.

---

## 📄 License

MIT License — feel free to use this project for learning or building on top of it.

---

<p align="center">Built with ❤️ using FastAPI & Python</p>
