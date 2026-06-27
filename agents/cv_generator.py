import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to your .env file.")

    return OpenAI(api_key=api_key)


def generate_cv(profile, cv_master, job):
    prompt = f"""
You are an expert engineering recruiter.

Rewrite Luis Justo's CV specifically for this vacancy.

Do NOT invent experience.
Do NOT invent skills.
Reorder and emphasise the most relevant experience.
Return the CV in professional Markdown.

Candidate Profile:
{profile}

Master CV:
{cv_master}

Job:
Company: {job['company']}
Title: {job['title']}
Location: {job['location']}

Description:
{job['description'][:6000]}
"""

    client = get_client()

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return response.output_text
