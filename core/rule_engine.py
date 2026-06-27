import json

from config.settings import DNA_PATH


def load_dna():
    with open(DNA_PATH, encoding="utf-8") as file:
        return json.load(file)


def contains_any(text, items):
    return any(item.lower() in text for item in items)


def evaluate_job(job):
    dna = load_dna()

    title = job.get("title", "").lower()
    description = job.get("description", "").lower()
    location = job.get("location", "").lower()
    country = job.get("country", "")

    full_text = f"{title} {description} {location}"

    hard_reject_terms = [
        "buyer",
        "procurement",
        "purchasing",
        "warehouse manager",
        "marketing",
        "sales",
        "account executive",
        "business development",
        "software",
        "backend",
        "frontend",
        "data scientist",
        "data analyst",
        "cybersecurity",
        "finance",
        "brand manager"
    ]

    title_positive_terms = [
        "maintenance",
        "mechanical",
        "production engineer",
        "manufacturing engineer",
        "industrial engineer",
        "process engineer",
        "design engineer",
        "project engineer",
        "reliability engineer",
        "plant engineer",
        "konstrukteur",
        "maschinenbau",
        "entwicklungsingenieur",
        "fertigungsingenieur",
        "produktionsingenieur",
        "instandhaltung",
        "anlagenbau"
    ]

    if contains_any(title, hard_reject_terms):
        return {
            "pass": False,
            "score": 0,
            "reasons": ["Hard reject term found in title."]
        }

    score = 0
    reasons = []

    if contains_any(title, title_positive_terms):
        score += 60
    else:
        reasons.append("Title does not strongly match target roles.")

    skill_points = 0

    for skill in dna["skills"]:
        if skill.lower() in full_text:
            skill_points += 2

    score += min(skill_points, 25)

    if country in dna["target_countries"]:
        score += 10
    else:
        reasons.append("Country outside target list.")

    if dna["mobility"]["relocation"]:
        score += 5

    return {
        "pass": score >= 45,
        "score": score,
        "reasons": reasons
    }
