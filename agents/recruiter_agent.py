import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from agents.cv_generator import generate_cv
from config.settings import PROFILE_PATH, CV_MASTER_PATH, OUTPUT_DIR
from core.rule_engine import evaluate_job
from database.db import get_unscored_jobs, update_job_score
from utils.files import safe_filename


load_dotenv()


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to your .env file.")

    return OpenAI(api_key=api_key)


def load_profile():
    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_cv_master():
    with open(CV_MASTER_PATH, "r", encoding="utf-8") as file:
        return file.read()


def score_job_with_gpt(profile, cv_master, job, rule_report):
    prompt = f"""
You are an expert engineering recruiter.

Your task is to evaluate whether this job is a good opportunity for Luis Justo.

Candidate Profile:
{json.dumps(profile, indent=2)}

Candidate Master CV:
{cv_master}

Rule Engine Report:
{json.dumps(rule_report, indent=2)}

Job:
Company: {job["company"]}
Title: {job["title"]}
Location: {job["location"]}
Country: {job["country"]}

Description:
{job["description"][:5000]}

Important context:
- Luis wants to return to Mechanical Engineering, Maintenance, Production, Manufacturing, Mechanical Design or Industrial Engineering.
- Luis is open to relocation.
- Luis has experience with DIN, DIN EN, machine standards, mechanical construction and HVAC.
- Penalize pure software, sales, marketing, finance, data and cybersecurity roles.
- Prefer roles in industrial, manufacturing, maintenance, mechanical design, production, energy, automotive, aerospace, rail, plant engineering or heavy machinery environments.
- Do not treat relocation as a negative point.
- Do not treat DIN, EN, CE documentation, Machinery Directive, HVAC or machine standards as missing unless the job requires deep specialist experience beyond general engineering knowledge.

Return ONLY valid JSON:

{{
  "overall_score": 0,
  "technical_match": 0,
  "career_match": 0,
  "location_match": 0,
  "salary_match": 0,
  "recommendation": "APPLY or MAYBE or SKIP",
  "strengths": [],
  "concerns": [],
  "summary": ""
}}
"""

    client = get_client()

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return json.loads(response.output_text)


def generate_cv_for_job(profile, cv_master, job, analysis):
    recommendation = analysis.get("recommendation", "").upper()

    if recommendation not in ["APPLY", "MAYBE"]:
        return None

    cv = generate_cv(
        profile,
        cv_master,
        job
    )

    OUTPUT_DIR.mkdir(exist_ok=True)

    filename = safe_filename(
        f"CV_{job['company']}_{job['title']}.md"
    )

    output_path = OUTPUT_DIR / filename

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(cv)

    return str(output_path)


def run_recruiter(limit=10):
    profile = load_profile()
    cv_master = load_cv_master()

    jobs = get_unscored_jobs(limit=500)

    results = []

    for job in jobs:
        rule_report = evaluate_job(job)

        if not rule_report["pass"]:
            continue

        analysis = score_job_with_gpt(
            profile=profile,
            cv_master=cv_master,
            job=job,
            rule_report=rule_report
        )

        update_job_score(
            job_id=job["id"],
            score=analysis["overall_score"]
        )

        results.append({
            "job": job,
            "rule": rule_report,
            "analysis": analysis,
            "cv_file": None
        })

        if len(results) >= limit:
            break

    return results
