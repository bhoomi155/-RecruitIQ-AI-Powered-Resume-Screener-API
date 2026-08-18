"""
Core analysis engine for RecruitIQ.

Responsibilities:
  1. Extract skills, experience (years), and education level from raw text
  2. Compare resume skills against job-description skills
  3. Compute an overall match score (TF-IDF/cosine similarity blended with skill overlap)
  4. Produce a final recommendation label
"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills_data import ALL_SKILLS


def _build_skill_pattern():
    """Compile one big regex with word boundaries, longest skills first so
    e.g. 'Machine Learning' matches before 'Machine'."""
    escaped = sorted((re.escape(s) for s in ALL_SKILLS), key=len, reverse=True)
    pattern = r"(?<![\w+#.])(" + "|".join(escaped) + r")(?![\w+#])"
    return re.compile(pattern, re.IGNORECASE)


_SKILL_PATTERN = _build_skill_pattern()

# Canonical casing lookup so "python" and "PYTHON" both map to "Python"
_CANONICAL = {s.lower(): s for s in ALL_SKILLS}


def extract_skills(text: str) -> set:
    """Return the set of canonical skill names found in the given text."""
    if not text:
        return set()
    found = _SKILL_PATTERN.findall(text)
    return {_CANONICAL.get(f.lower(), f) for f in found}


def extract_experience_years(text: str) -> float:
    """Best-effort extraction of total years of experience mentioned in text."""
    if not text:
        return 0.0
    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)\s*(?:of)?\s*experience",
        r"experience\s*(?:of)?\s*(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)",
    ]
    matches = []
    for p in patterns:
        matches += [float(m) for m in re.findall(p, text, re.IGNORECASE)]
    return max(matches) if matches else 0.0


def extract_education(text: str) -> list:
    """Return education-related keywords/degrees found in the text."""
    edu_keywords = [
        "PhD", "Master", "MBA", "M.Tech", "M.Sc", "M.E.",
        "Bachelor", "B.Tech", "B.Sc", "B.E.",
    ]
    found = []
    for kw in edu_keywords:
        if re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)", text, re.IGNORECASE):
            found.append(kw)
    return found


def compute_text_similarity(resume_text: str, jd_text: str) -> float:
    """TF-IDF + cosine similarity between resume and job description, as a 0-100 score."""
    if not resume_text.strip() or not jd_text.strip():
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return round(float(similarity) * 100, 2)
    except ValueError:
        # Happens if vocabulary is empty after stop-word removal
        return 0.0


def analyze(resume_text: str, jd_text: str) -> dict:
    """Run the full analysis pipeline and return a structured result dict."""
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched_skills = sorted(resume_skills & jd_skills)
    missing_skills = sorted(jd_skills - resume_skills)
    extra_skills = sorted(resume_skills - jd_skills)

    # Skill overlap score: what fraction of the JD's required skills the resume covers
    skill_overlap_score = (
        round((len(matched_skills) / len(jd_skills)) * 100, 2) if jd_skills else 0.0
    )

    text_similarity_score = compute_text_similarity(resume_text, jd_text)

    # Blend: skill coverage weighted higher since it's the more literal signal,
    # semantic/TF-IDF similarity fills in context TF-IDF alone would miss.
    match_score = round((skill_overlap_score * 0.65) + (text_similarity_score * 0.35), 2)

    years_experience = extract_experience_years(resume_text)
    education = extract_education(resume_text)

    recommendation, reason = get_recommendation(match_score, len(missing_skills))

    return {
        "match_score": match_score,
        "skill_overlap_score": skill_overlap_score,
        "text_similarity_score": text_similarity_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "years_experience": years_experience,
        "education": education,
        "recommendation": recommendation,
        "recommendation_reason": reason,
        "total_jd_skills": len(jd_skills),
        "total_resume_skills": len(resume_skills),
    }


def get_recommendation(match_score: float, missing_count: int) -> tuple:
    """Map a numeric score to a human-readable recommendation + short reason."""
    if match_score >= 75:
        return "Strong Candidate", "High overlap with required skills and strong contextual match to the job description."
    elif match_score >= 50:
        return "Good Candidate", "Solid alignment with the role, though some relevant skills are missing."
    else:
        return "Low Match", f"Significant gaps found ({missing_count} required skills missing) relative to the job description."
