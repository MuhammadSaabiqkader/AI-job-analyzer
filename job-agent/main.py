import re
import json
import ollama

from skills import SKILLS

MODEL = "qwen3:4b"

PREFERRED_WORDS = [
    "preferred", "optional", "nice to have",
    "nice-to-have", "desirable", "bonus",
]


def has_skill(skill: str, text: str) -> bool:
    return SKILLS[skill].search(text) is not None


def analyze_resume(resume: str) -> list:
    return [skill for skill in SKILLS if has_skill(skill, resume)]


def compare_resume_with_job(resume: str, job_description: str) -> dict:
    resume_skills = analyze_resume(resume)
    required, preferred = [], []

    # Split on lines and sentence endings, keeping Node.js and .NET whole.
    sections = re.split(r"\n|[.!?;](?=\s|$)", job_description)

    for skill in SKILLS:
        lines = [s.lower() for s in sections if has_skill(skill, s)]
        if not lines:
            continue
        # Required wins if a skill is mentioned both ways.
        if all(any(w in line for w in PREFERRED_WORDS) for line in lines):
            preferred.append(skill)
        else:
            required.append(skill)

    matching = [s for s in required if s in resume_skills]
    percentage = round(len(matching) / len(required) * 100, 2) if required else 0

    return {
        "resume_skills": resume_skills,
        "required_skills": required,
        "matching_skills": matching,
        "missing_skills": [s for s in required if s not in resume_skills],
        "preferred_skills": preferred,
        "matching_preferred": [s for s in preferred if s in resume_skills],
        "missing_preferred": [s for s in preferred if s not in resume_skills],
        "match_percentage": percentage,
    }


def run_agent(resume: str, job_description: str) -> dict:
    """Calculate the match in Python, then let the local model explain it."""
    analysis = compare_resume_with_job(resume, job_description)

    response = ollama.chat(
        model=MODEL,
        think=False,
        messages=[
            {
                "role": "system",
                "content": (
                    "Explain this resume analysis using ONLY the JSON given. "
                    "Do not invent numbers, skills, projects or priorities. "
                    "match_percentage covers required skills only. "
                    "Suggest adding a skill only if the person truly has it. "
                    "Use under 150 words. Do not mention the word count."
                ),
            },
            {"role": "user", "content": json.dumps(analysis)},
        ],
    )

    # Drop any thinking text the model leaks before </think>
    answer = response.message.content.split("</think>")[-1].strip()

    return {"analysis": analysis, "ai_answer": answer}


if __name__ == "__main__":
    result = run_agent(
        "I know Python, SQL and Node.js.",
        "Required: Python, SQL, Node.js, AutoCAD. Docker is preferred.",
    )
    print(json.dumps(result["analysis"], indent=4))
    print(result["ai_answer"])