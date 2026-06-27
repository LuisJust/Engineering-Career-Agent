GOOD_KEYWORDS = [
    "maintenance",
    "production engineer",
    "mechanical engineer",
    "mechanical design",
    "manufacturing",
    "industrial engineer",
    "process engineer",
    "reliability",
    "plant engineer",
    "cad",
    "solidworks",
    "catia",
    "siemens nx",
    "project engineer",
    "konstrukteur",
    "maschinenbau",
    "entwicklungsingenieur",
    "fertigung",
    "produktion",
    "instandhaltung",
    "wartung",
    "anlagenbau"
]

BAD_KEYWORDS = [
    "software",
    "backend",
    "frontend",
    "full stack",
    "marketing",
    "sales",
    "account executive",
    "business development",
    "cybersecurity",
    "data analyst",
    "devops",
    "finance",
    "finanzen",
    "cashmanagement",
    "liquidität",
    "buchhaltung",
    "treasurer",
    "immobilien"
]


def is_relevant_engineering_job(job):
    text = (
        job.get("title", "") + " " +
        job.get("description", "") + " " +
        job.get("location", "")
    ).lower()

    has_good = any(keyword in text for keyword in GOOD_KEYWORDS)
    has_bad = any(keyword in text for keyword in BAD_KEYWORDS)

    return has_good and not has_bad


def filter_jobs(jobs):
    return [
        job for job in jobs
        if is_relevant_engineering_job(job)
    ]