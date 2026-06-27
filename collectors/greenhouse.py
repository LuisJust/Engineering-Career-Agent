import json

import requests

from config.settings import COMPANIES_PATH


SOURCE = "greenhouse"

GOOD_KEYWORDS = [
    "mechanical",
    "manufacturing",
    "production",
    "maintenance",
    "industrial",
    "process",
    "design engineer",
    "quality engineer",
    "reliability",
    "hardware",
    "automation",
    "plant"
]

BAD_KEYWORDS = [
    "software",
    "backend",
    "frontend",
    "sales",
    "marketing",
    "account executive",
    "business development",
    "data scientist",
    "recruiter",
    "finance"
]


def load_companies():
    with open(COMPANIES_PATH, encoding="utf-8") as file:
        config = json.load(file)

    return config["greenhouse"]


def normalize_job(raw_job, company):
    return {
        "company": company,
        "title": raw_job.get("title", ""),
        "location": raw_job.get("location", {}).get("name", ""),
        "country": "",
        "url": raw_job.get("absolute_url", ""),
        "description": raw_job.get("content", ""),
        "salary_advertised": None,
        "source": SOURCE
    }


def is_relevant(job):
    text = (
        job["title"] + " " +
        job["description"] + " " +
        job["location"]
    ).lower()

    good = any(keyword in text for keyword in GOOD_KEYWORDS)
    bad = any(keyword in text for keyword in BAD_KEYWORDS)

    return good and not bad


def collect():
    jobs = []

    for company in load_companies():
        url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs?content=true"

        try:
            response = requests.get(url, timeout=20)

            if response.status_code != 200:
                continue

            data = response.json()

            for raw_job in data.get("jobs", []):
                job = normalize_job(raw_job, company)

                if is_relevant(job):
                    jobs.append(job)

        except Exception:
            continue

    return jobs
