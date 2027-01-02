import logging
import os
from datetime import date
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, StringConstraints

from agent import run_agent
from database import save_analysis, get_analysis_history
from upload import router as upload_router

HISTORY = os.getenv("ENABLE_HISTORY", "true") == "true"
DAILY_LIMIT = int(os.getenv("DAILY_LIMIT", "1000"))
used = {}

app = FastAPI(title="AI Job Analyzer")
app.include_router(upload_router)
logger = logging.getLogger(__name__)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("ALLOWED_ORIGIN", "http://localhost:5173")],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

Text = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=20000),
]


class JobRequest(BaseModel):
    resume: Text
    job_description: Text


@app.get("/")
def home():
    return {"message": "AI Job Analyzer API is running!"}


@app.post("/analyze")
def analyze(request: JobRequest):
    today = date.today()
    if used.get(today, 0) >= DAILY_LIMIT:
        raise HTTPException(429, "Daily limit reached. Try again tomorrow.")
    used[today] = used.get(today, 0) + 1
    try:
        result = run_agent(request.resume, request.job_description)
        if HISTORY:
            save_analysis(request.resume, request.job_description,
                          result["analysis"], result["ai_answer"])
    except Exception:
        logger.exception("Analysis failed")
        raise HTTPException(500, "Analysis failed. Please try again.")
    return {"message": "Analysis completed!", **result}


@app.get("/history")
def history(limit: int = Query(default=20, ge=1, le=100)):
    if not HISTORY:
        raise HTTPException(404, "History is turned off.")
    try:
        records = get_analysis_history(limit)
    except Exception:
        logger.exception("History failed")
        raise HTTPException(500, "Could not load history.")
    return {"total_records": len(records), "history": records}
