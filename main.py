"""
RecruitIQ - AI-powered resume screening system.

Run with:
    python -m uvicorn main:app --reload

Open:
    http://127.0.0.1:8000
"""

import time
import traceback

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    HTTPException
)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

import database
import nlp_engine
from parser import extract_text


# ---------------------------------------------------------
# APP CONFIGURATION
# ---------------------------------------------------------

app = FastAPI(
    title="RecruitIQ",
    description="AI-powered resume screening system"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# STARTUP
# ---------------------------------------------------------

@app.on_event("startup")
def startup():
    print("\n========================================")
    print("        RECRUITIQ SERVER STARTED")
    print("========================================")

    try:
        database.init_db()
        print("[DATABASE] Database initialized successfully.")
    except Exception as e:
        print("[DATABASE ERROR]", str(e))
        traceback.print_exc()


# ---------------------------------------------------------
# ANALYZE RESUME
# ---------------------------------------------------------

@app.post("/api/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    job_title: str = Form("")
):

    total_start = time.time()

    print("\n")
    print("========================================")
    print("        NEW RESUME ANALYSIS")
    print("========================================")

    # -----------------------------------------------------
    # 1. VALIDATE JOB DESCRIPTION
    # -----------------------------------------------------

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    print("[INFO] Job title:", job_title or "Untitled Role")
    print("[INFO] Resume:", resume.filename)

    # -----------------------------------------------------
    # 2. READ UPLOADED FILE
    # -----------------------------------------------------

    try:

        file_start = time.time()

        file_bytes = await resume.read()

        file_time = time.time() - file_start

        print(
            f"[FILE] Read completed in {file_time:.2f} seconds"
        )

        print(
            f"[FILE] Size: {len(file_bytes) / 1024:.2f} KB"
        )

    except Exception as e:

        print("[FILE ERROR]", str(e))

        raise HTTPException(
            status_code=400,
            detail="Could not read uploaded resume."
        )

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume file is empty."
        )

    # -----------------------------------------------------
    # 3. EXTRACT RESUME TEXT
    # -----------------------------------------------------

    try:

        extraction_start = time.time()

        print("\n[1/3] EXTRACTING RESUME TEXT...")
        print("----------------------------------------")

        resume_text = extract_text(
            resume.filename,
            file_bytes
        )

        extraction_time = time.time() - extraction_start

        print(
            f"[1/3] EXTRACTION COMPLETED "
            f"in {extraction_time:.2f} seconds"
        )

        print(
            f"[TEXT] Characters extracted: "
            f"{len(resume_text)}"
        )

        print(
            f"[TEXT] Words approximately: "
            f"{len(resume_text.split())}"
        )

    except ValueError as e:

        print("[PARSER ERROR]", str(e))

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        print("\n[PARSER ERROR]")
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Resume parsing failed: {str(e)}"
        )

    # -----------------------------------------------------
    # 4. CHECK EXTRACTED TEXT
    # -----------------------------------------------------

    if not resume_text or not resume_text.strip():

        print("[ERROR] No text extracted from resume.")

        raise HTTPException(
            status_code=422,
            detail=(
                "Could not extract any text from the resume. "
                "The PDF may be scanned/image-based."
            )
        )

    # -----------------------------------------------------
    # 5. NLP ANALYSIS
    # -----------------------------------------------------

    try:

        nlp_start = time.time()

        print("\n[2/3] STARTING NLP ANALYSIS...")
        print("----------------------------------------")

        result = nlp_engine.analyze(
            resume_text,
            job_description
        )

        nlp_time = time.time() - nlp_start

        print(
            f"[2/3] NLP ANALYSIS COMPLETED "
            f"in {nlp_time:.2f} seconds"
        )

    except Exception as e:

        print("\n[NLP ERROR]")
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(e)}"
        )

    # -----------------------------------------------------
    # 6. VALIDATE NLP RESULT
    # -----------------------------------------------------

    if not isinstance(result, dict):

        print("[ERROR] NLP engine did not return a dictionary.")

        raise HTTPException(
            status_code=500,
            detail="NLP engine returned an invalid result."
        )

    print("[NLP] Result generated successfully.")

    # -----------------------------------------------------
    # 7. SAVE RESULT TO DATABASE
    # -----------------------------------------------------

    try:

        database_start = time.time()

        print("\n[3/3] SAVING ANALYSIS...")
        print("----------------------------------------")

        record_id = database.save_analysis(
            resume_filename=resume.filename,
            job_title=job_title or "Untitled Role",
            result=result
        )

        database_time = time.time() - database_start

        print(
            f"[3/3] DATABASE SAVE COMPLETED "
            f"in {database_time:.2f} seconds"
        )

    except Exception as e:

        print("\n[DATABASE ERROR]")
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Could not save analysis: {str(e)}"
        )

    # -----------------------------------------------------
    # 8. TOTAL TIME
    # -----------------------------------------------------

    total_time = time.time() - total_start

    print("\n========================================")
    print("        ANALYSIS COMPLETED")
    print("========================================")

    print(
        f"Total processing time: "
        f"{total_time:.2f} seconds"
    )

    print("========================================\n")

    # -----------------------------------------------------
    # 9. RETURN RESULT
    # -----------------------------------------------------

    return {
        "id": record_id,
        "resume_filename": resume.filename,
        "job_title": job_title or "Untitled Role",
        **result
    }


# ---------------------------------------------------------
# HISTORY
# ---------------------------------------------------------

@app.get("/api/history")
def history(limit: int = 20):

    try:

        return database.get_history(
            limit=limit
        )

    except Exception as e:

        print("[HISTORY ERROR]", str(e))

        raise HTTPException(
            status_code=500,
            detail="Could not load scan history."
        )


# ---------------------------------------------------------
# CLEAR HISTORY
# ---------------------------------------------------------

@app.delete("/api/history")
def clear_history():

    try:

        database.delete_history()

        return {
            "status": "cleared"
        }

    except Exception as e:

        print("[DELETE HISTORY ERROR]", str(e))

        raise HTTPException(
            status_code=500,
            detail="Could not clear history."
        )


# ---------------------------------------------------------
# HEALTH CHECK
# ---------------------------------------------------------

@app.get("/api/health")
def health():

    return {
        "status": "ok"
    }


# ---------------------------------------------------------
# SERVE FRONTEND
# ---------------------------------------------------------

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


@app.get("/")
def serve_index():

    return FileResponse(
        "static/index.html"
    )