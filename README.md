# AI Job Analyzer

A tool-using AI agent that compares a resume with a job description.

**Stack:** React, TypeScript, Tailwind CSS, FastAPI, PostgreSQL, Ollama (qwen3:4b)

## Features
- PDF and DOCX resume upload
- Required and preferred skill matching, with the score calculated in Python
- An agent that checks resume evidence and reports requirements outside the skill list
- Analysis history

## Run locally
1. Create a PostgreSQL database named job_analyzer, then run:

```sql
CREATE TABLE analyses (
  id SERIAL PRIMARY KEY,
  resume_text TEXT,
  job_description TEXT,
  matching_skills JSONB,
  missing_skills JSONB,
  match_percentage REAL,
  ai_answer TEXT,
  created_at TIMESTAMP DEFAULT now()
);
```

2. Add DB_PASSWORD=your-password to job-agent/.env
3. Run: ollama pull qwen3:4b
4. Backend: cd job-agent, pip install -r requirements.txt, python -m uvicorn api:app --reload
5. Frontend: cd frontend, npm install, npm run dev

## Limitations
- Keyword matching does not measure proficiency
- No login, so it is for local use only
