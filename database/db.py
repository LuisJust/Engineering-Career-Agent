import sqlite3
from datetime import datetime

from config.settings import DATABASE_PATH


STATUS_FOUND = "FOUND"
STATUS_APPROVED = "APPROVED"
STATUS_REJECTED = "REJECTED"
STATUS_APPLIED = "APPLIED"
STATUS_INTERVIEW = "INTERVIEW"
STATUS_OFFER = "OFFER"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        title TEXT,
        location TEXT,
        country TEXT,
        url TEXT UNIQUE,
        description TEXT,
        salary_advertised TEXT,
        salary_expected TEXT,
        score INTEGER,
        status TEXT DEFAULT 'FOUND',
        created_at TEXT,
        updated_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_url TEXT,
        note TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_job(job, score=None, status=STATUS_FOUND, salary_expected=None):
    now = datetime.now().isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO jobs (
        company,
        title,
        location,
        country,
        url,
        description,
        salary_advertised,
        salary_expected,
        score,
        status,
        created_at,
        updated_at
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        job.get("company"),
        job.get("title"),
        job.get("location"),
        job.get("country"),
        job.get("url"),
        job.get("description"),
        job.get("salary_advertised"),
        salary_expected,
        score,
        status,
        now,
        now
    ))

    conn.commit()
    conn.close()


def get_unscored_jobs(limit=10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, company, title, location, country, url, description
    FROM jobs
    WHERE score IS NULL
    ORDER BY created_at DESC
    LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "company": row[1],
            "title": row[2],
            "location": row[3],
            "country": row[4],
            "url": row[5],
            "description": row[6]
        }
        for row in rows
    ]


def get_all_jobs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        company,
        title,
        location,
        country,
        url,
        description,
        salary_advertised,
        salary_expected,
        score,
        status,
        created_at,
        updated_at
    FROM jobs
    ORDER BY
        score DESC,
        created_at DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "company": row[1],
            "title": row[2],
            "location": row[3],
            "country": row[4],
            "url": row[5],
            "description": row[6],
            "salary_advertised": row[7],
            "salary_expected": row[8],
            "score": row[9],
            "status": row[10],
            "created_at": row[11],
            "updated_at": row[12]
        }
        for row in rows
    ]


def update_job_score(job_id, score):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE jobs
    SET score = ?, updated_at = ?
    WHERE id = ?
    """, (
        score,
        datetime.now().isoformat(),
        job_id
    ))

    conn.commit()
    conn.close()


def update_job_status(job_url, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE jobs
    SET status = ?, updated_at = ?
    WHERE url = ?
    """, (
        status,
        datetime.now().isoformat(),
        job_url
    ))

    conn.commit()
    conn.close()


def update_salary_expected(job_url, salary_expected):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE jobs
    SET salary_expected = ?, updated_at = ?
    WHERE url = ?
    """, (
        salary_expected,
        datetime.now().isoformat(),
        job_url
    ))

    conn.commit()
    conn.close()


def add_note(job_url, note):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO notes (
        job_url,
        note,
        created_at
    )
    VALUES (?, ?, ?)
    """, (
        job_url,
        note,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_statistics():
    jobs = get_all_jobs()

    return {
        "total_jobs": len(jobs),
        "scored_jobs": len([job for job in jobs if job["score"] is not None]),
        "approved_jobs": len([job for job in jobs if job["status"] == STATUS_APPROVED]),
        "applied_jobs": len([job for job in jobs if job["status"] == STATUS_APPLIED]),
        "interview_jobs": len([job for job in jobs if job["status"] == STATUS_INTERVIEW])
    }
