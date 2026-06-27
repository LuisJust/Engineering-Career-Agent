import json

import streamlit as st

from agents.cv_generator import generate_cv
from config.settings import CV_MASTER_PATH, OUTPUT_DIR, PROFILE_PATH
from database.db import (
    get_all_jobs,
    get_statistics,
    update_job_status,
    update_salary_expected,
    STATUS_APPROVED,
    STATUS_REJECTED,
    STATUS_APPLIED,
    STATUS_INTERVIEW,
)
from utils.files import safe_filename


def load_profile():
    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def load_cv_master():
    with open(CV_MASTER_PATH, "r", encoding="utf-8") as file:
        return file.read()


def generate_cv_file(job):
    profile = load_profile()
    cv_master = load_cv_master()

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


st.set_page_config(
    page_title="Engineering Career Agent",
    page_icon="🛠️",
    layout="wide"
)

st.title("🛠️ Engineering Career Agent")
st.caption("Mechanical Engineering Career Dashboard")

stats = get_statistics()

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Jobs", stats["total_jobs"])
c2.metric("Scored", stats["scored_jobs"])
c3.metric("Approved", stats["approved_jobs"])
c4.metric("Applied", stats["applied_jobs"])
c5.metric("Interview", stats["interview_jobs"])

st.divider()

jobs = get_all_jobs()

if not jobs:
    st.warning("No jobs in database. Run the Scout Agent first.")
    st.stop()

status_options = [
    "ALL",
    "FOUND",
    "APPROVED",
    "REJECTED",
    "APPLIED",
    "INTERVIEW",
    "OFFER"
]

status_filter = st.selectbox(
    "Filter by status",
    status_options
)

min_score = st.slider(
    "Minimum score",
    min_value=0,
    max_value=100,
    value=0
)

filtered_jobs = []

for job in jobs:
    score = job["score"] if job["score"] is not None else 0

    if status_filter != "ALL" and job["status"] != status_filter:
        continue

    if score < min_score:
        continue

    filtered_jobs.append(job)

st.write(f"Showing {len(filtered_jobs)} jobs")

for job in filtered_jobs:

    score = job["score"] if job["score"] is not None else "-"

    with st.container(border=True):

        top_left, top_right = st.columns([3, 1])

        with top_left:
            st.subheader(job["title"])
            st.write(f"**Company:** {job['company']}")
            st.write(f"**Location:** {job['location']}")
            st.write(f"**Country:** {job['country']}")
            st.write(f"**Score:** {score}")
            st.write(f"**Status:** {job['status']}")

        with top_right:
            if job["url"]:
                st.link_button("Open Job", job["url"])

        salary = st.text_input(
            "Expected Salary",
            value=job["salary_expected"] or "",
            key=f"salary_{job['id']}"
        )

        button_col1, button_col2, button_col3, button_col4, button_col5 = st.columns(5)

        with button_col1:
            if st.button("💾 Save Salary", key=f"save_salary_{job['id']}"):
                update_salary_expected(job["url"], salary)
                st.success("Salary saved.")
                st.rerun()

        with button_col2:
            if st.button("✅ Approve", key=f"approve_{job['id']}"):
                update_job_status(job["url"], STATUS_APPROVED)
                st.rerun()

        with button_col3:
            if st.button("❌ Reject", key=f"reject_{job['id']}"):
                update_job_status(job["url"], STATUS_REJECTED)
                st.rerun()

        with button_col4:
            if st.button("📤 Applied", key=f"applied_{job['id']}"):
                update_job_status(job["url"], STATUS_APPLIED)
                st.rerun()

        with button_col5:
            if st.button("🎯 Interview", key=f"interview_{job['id']}"):
                update_job_status(job["url"], STATUS_INTERVIEW)
                st.rerun()

        if st.button("📄 Generate CV", key=f"generate_cv_{job['id']}"):
            with st.spinner("Generating tailored CV..."):
                filename = generate_cv_file(job)

            st.success(f"CV generated: {filename}")
