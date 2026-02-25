# 🧠 RecruitIQ — AI-Powered Resume Screener API

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

> Upload candidate resumes and get instant AI-powered scores, skill extraction, experience analysis, and ranked comparisons — all via a clean REST API with a live analytics dashboard.

---

## 🚀 Demo

![RecruitIQ Dashboard](https://i.imgur.com/placeholder.png)
> *Dark-themed analytics dashboard with real-time score distribution, top skills, and education breakdown*

---

## ✨ Features

- 📄 **Resume Upload & Screening** — Upload `.txt` or `.md` resumes and receive an instant AI score (0–100)
- 🧠 **Skill Extraction** — Automatically identifies and ranks technical and soft skills
- 📊 **Analytics Dashboard** — Visual breakdown of score distribution, top skills, and education levels
- 🔍 **Resume Comparison** — Compare two candidates head-to-head via API
- 🗂️ **Job Description Matching** — Paste a JD to match and score candidates against it
- 📋 **Full CRUD API** — Create, read, and delete screened resumes
- 📖 **Auto Swagger Docs** — Interactive API docs at `/docs`

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI (Python) |
| Database | SQLite |
| Server | Uvicorn (ASGI) |
| Frontend | HTML, CSS, JavaScript |
| API Docs | Swagger UI / OpenAPI 3.1 |

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/recruitiq.git
cd recruitiq

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
python -m uvicorn main:app --reload
```

Then open your browser at:
- 🌐 **Dashboard** → http://127.0.0.1:8000
- 📖 **API Docs** → http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Analytics Dashboard |
| `POST` | `/api/resumes/upload` | Upload and screen a resume |
| `GET` | `/api/resumes` | Get all screened resumes |
| `GET` | `/api/resumes/{resume_id}` | Get a specific resume by ID |
| `DELETE` | `/api/resumes/{resume_id}` | Delete a resume |
| `GET` | `/api/analytics` | Get aggregate analytics |
| `GET` | `/api/resumes/compare/{id1}/{id2}` | Compare two resumes |

---

## 📊 How Scoring Works

Resumes are evaluated across multiple dimensions:

- **Skills match** — Detected tech stack and tools
- **Experience signals** — Years of experience, seniority keywords
- **Education level** — Degree type detection
- **Job description alignment** — Cosine similarity against provided JD (optional)

Scores range from **0–100**, where 90+ indicates a strong candidate match.

---

## 🗂️ Project Structure

```
recruitiq/
├── main.py              # FastAPI app, routes, DB logic
├── requirements.txt     # Python dependencies
├── resumes.db           # SQLite database (auto-created)
└── static/
    └── index.html       # Analytics dashboard frontend
```

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

---

## 📄 License

MIT License — feel free to use this project for learning or building on top of it.

---

<p align="center">Built with ❤️ using FastAPI & Python</p>
