import logging
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, StringConstraints

from agent import run_agent
from database import save_analysis, get_analysis_history
from upload import router as upload_router

app = FastAPI(title="AI Job Analyzer")
app.include_router(upload_router)
logger = logging.getLogger(__name__)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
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
    try:
        result = run_agent(request.resume, request.job_description)
        save_analysis(
            request.resume,
            request.job_description,
            result["analysis"],
            result["ai_answer"],
        )
    except Exception:
        logger.exception("Analysis failed")
        raise HTTPException(500, "Analysis failed. Please try again.")

    return {
        "message": "Analysis completed and saved!",
        "analysis": result["analysis"],
        "ai_answer": result["ai_answer"],
    }


@app.get("/history")
def history(limit: int = Query(default=20, ge=1, le=100)):
    try:
        records = get_analysis_history(limit)
    except Exception:
        logger.exception("History failed")
        raise HTTPException(500, "Could not load history.")

    return {"total_records": len(records), "history": records}