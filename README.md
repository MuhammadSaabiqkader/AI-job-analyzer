# AI Job Analysis Agent

An AI-powered job analysis agent that evaluates the alignment between a candidate's resume and a job description. It combines deterministic skill matching with tool-based AI reasoning to identify supporting resume evidence and highlight requirements that may not be explicitly represented in the candidate's listed skills.

**Live Demo:** https://ai-job-analyzer-nine.vercel.app/  
**Source Code:** https://github.com/MuhammadSaabiqkader/AI-job-analyzer

## Overview

The agent accepts a resume and a job description, then performs a structured analysis of their alignment. Python handles skill extraction and match-score calculation, while the AI agent uses tools to inspect resume evidence and identify additional job requirements.

The frontend provides an interface for interacting with the agent; the analysis workflow is handled by the backend.

## Key Features

- Supports resume uploads in PDF and DOCX formats.
- Identifies matching and missing skills based on the job description.
- Calculates a skills match score using Python-based logic.
- Uses AI tool calling to locate resume evidence for specific skills.
- Identifies job requirements that are not covered by the configured skill list.
- Provides structured analysis and recommendations.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend and API | Python, FastAPI |
| Agent and tool execution | Python tool-calling workflow |
| Language models | Ollama (local development), Groq API (deployed environment) |
| Frontend | React, TypeScript, Tailwind CSS |
| Database | PostgreSQL |
| Deployment | Vercel (frontend), Render (backend) |

## How the Agent Works

1. The user provides a resume and a job description.
2. The backend extracts text from the uploaded document.
3. Python-based logic identifies matching and missing skills and calculates a match score.
4. The AI agent uses tools to locate supporting evidence in the resume and examine requirements not covered by the configured skill list.
5. The system returns the analysis to the frontend.

## Run Locally

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Ollama

### 1. Clone the repository

```bash
git clone https://github.com/MuhammadSaabiqkader/AI-job-analyzer.git
cd AI-job-analyzer
```

### 2. Configure the database

Create a PostgreSQL database named `job_analyzer`, then execute:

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

### 3. Configure environment variables

Create a `.env` file in the `job-agent` directory and add your database password:

```env
DB_PASSWORD=your-password
```

Use your own local database credentials. Do not commit secrets or API keys to the repository.

### 4. Start the local language model

```bash
ollama pull qwen3:4b
```

### 5. Start the backend

```bash
cd job-agent
pip install -r requirements.txt
python -m uvicorn api:app --reload
```

### 6. Start the frontend

Open a second terminal from the repository root:

```bash
cd frontend
npm install
npm run dev
```

## Current Limitations

- Skill matching is based on configured patterns and keywords; it does not independently measure a candidate's actual proficiency.
- The analysis should be treated as decision support, not as a hiring decision or a guarantee of job suitability.
- The public demonstration does not currently provide user authentication. Avoid uploading resumes or job documents containing sensitive personal information.

## Project Purpose

This project demonstrates the development of an AI agent that combines backend API development, language-model tool calling, document processing, and deterministic analysis in a practical job-search use case.
