import json
import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()


def get_connection():
    return psycopg.connect(
        dbname="job_analyzer",
        user="postgres",
        password=os.environ["DB_PASSWORD"],
        host="127.0.0.1",
        port=5432,
    )


def save_analysis(resume, job_description, analysis, ai_answer):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO analyses (
                    resume_text, job_description, matching_skills,
                    missing_skills, match_percentage, ai_answer
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    resume,
                    job_description,
                    json.dumps(analysis["matching_skills"]),
                    json.dumps(analysis["missing_skills"]),
                    analysis["match_percentage"],
                    ai_answer,
                ),
            )
        connection.commit()
    finally:
        connection.close()


def get_analysis_history(limit=20):
    connection = get_connection()

    try:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT id, resume_text, job_description, matching_skills,
                       missing_skills, match_percentage, ai_answer, created_at
                FROM analyses
                ORDER BY id DESC
                LIMIT %s
                """,
                (limit,),
            )
            return cursor.fetchall()
    finally:
        connection.close()