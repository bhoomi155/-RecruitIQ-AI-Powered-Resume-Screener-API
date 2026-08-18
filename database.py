"""
SQLite persistence layer for RecruitIQ analysis history.
"""
import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "recruitiq.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_filename TEXT NOT NULL,
            job_title TEXT,
            match_score REAL NOT NULL,
            skill_overlap_score REAL,
            text_similarity_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            extra_skills TEXT,
            years_experience REAL,
            education TEXT,
            recommendation TEXT NOT NULL,
            recommendation_reason TEXT,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def save_analysis(resume_filename: str, job_title: str, result: dict) -> int:
    conn = get_connection()
    cur = conn.execute(
        """
        INSERT INTO analyses (
            resume_filename, job_title, match_score, skill_overlap_score,
            text_similarity_score, matched_skills, missing_skills, extra_skills,
            years_experience, education, recommendation, recommendation_reason, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            resume_filename,
            job_title,
            result["match_score"],
            result["skill_overlap_score"],
            result["text_similarity_score"],
            json.dumps(result["matched_skills"]),
            json.dumps(result["missing_skills"]),
            json.dumps(result["extra_skills"]),
            result["years_experience"],
            json.dumps(result["education"]),
            result["recommendation"],
            result["recommendation_reason"],
            datetime.utcnow().isoformat(),
        ),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def get_history(limit: int = 20) -> list:
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM analyses ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()

    history = []
    for row in rows:
        item = dict(row)
        for field in ("matched_skills", "missing_skills", "extra_skills", "education"):
            item[field] = json.loads(item[field]) if item[field] else []
        history.append(item)
    return history


def delete_history():
    conn = get_connection()
    conn.execute("DELETE FROM analyses")
    conn.commit()
    conn.close()
