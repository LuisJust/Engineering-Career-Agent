from collectors.arbeitnow import collect as collect_arbeitnow
from collectors.greenhouse import collect as collect_greenhouse
from database.db import init_db, save_job


def run_scout():
    init_db()

    all_jobs = []

    arbeitnow_jobs = collect_arbeitnow()
    greenhouse_jobs = collect_greenhouse()

    all_jobs.extend(arbeitnow_jobs)
    all_jobs.extend(greenhouse_jobs)

    for job in all_jobs:
        save_job(job)

    report = {
        "sources": {
            "arbeitnow": len(arbeitnow_jobs),
            "greenhouse": len(greenhouse_jobs)
        },
        "total_collected": len(all_jobs),
        "saved": len(all_jobs)
    }

    return report