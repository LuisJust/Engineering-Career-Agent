import requests


GOOD_KEYWORDS = [
    "maintenance",
    "mechanical",
    "production",
    "manufacturing",
    "industrial",
    "process",
    "design engineer",
    "project engineer",
    "reliability",
    "plant",
    "konstrukteur",
    "maschinenbau",
    "arbeitsvorbereitung",
    "fertigung",
    "produktion",
    "instandhaltung",
    "wartung",
    "anlagenbau",
    "entwicklungsingenieur"
]

BAD_KEYWORDS = [
    "marketing",
    "sales",
    "account executive",
    "business development",
    "software engineer",
    "frontend",
    "backend",
    "full stack",
    "cybersecurity",
    "data analyst",
    "brand manager",
    "finance",
    "buchhaltung"
]


SOURCE = "arbeitnow"


def normalize_job(job):
    return {
        "company": job.get("company_name", "Unknown"),
        "title": job.get("title", ""),
        "location": job.get("location", ""),
        "country": "Germany",
        "url": job.get("url", ""),
        "description": job.get("description", ""),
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

    url = "https://arbeitnow.com/api/job-board-api"

    response = requests.get(url)

    data = response.json()

    jobs = []

    for raw_job in data["data"]:

        job = normalize_job(raw_job)

        if is_relevant(job):
            jobs.append(job)

    return jobs