import os
import sqlite3

from dotenv import load_dotenv

from config.settings import (
    COMPANIES_PATH,
    CV_MASTER_PATH,
    DATABASE_PATH,
    DNA_PATH,
    OUTPUT_DIR,
    PROFILE_PATH,
)
from database.db import init_db


load_dotenv()


def check_file(path, label):
    if path.exists() and path.stat().st_size > 0:
        print(f"✅ {label}: {path}")
        return True

    print(f"❌ {label}: missing or empty ({path})")
    return False


def main():
    print("Engineering Career Agent - Health Check")
    print("=======================================")

    ok = True

    ok &= check_file(PROFILE_PATH, "Profile")
    ok &= check_file(DNA_PATH, "Candidate DNA")
    ok &= check_file(CV_MASTER_PATH, "CV Master")
    ok &= check_file(COMPANIES_PATH, "Companies config")

    OUTPUT_DIR.mkdir(exist_ok=True)
    print(f"✅ Output directory: {OUTPUT_DIR}")

    if os.getenv("OPENAI_API_KEY"):
        print("✅ OpenAI API key: present")
    else:
        print("⚠️ OpenAI API key: missing. GPT features will not work until .env is configured.")

    try:
        init_db()
        sqlite3.connect(DATABASE_PATH).close()
        print(f"✅ Database: {DATABASE_PATH}")
    except Exception as error:
        print(f"❌ Database: {error}")
        ok = False

    print("=======================================")

    if ok:
        print("All required local files are ready.")
    else:
        print("Some required files are missing. Fix them before running the app.")


if __name__ == "__main__":
    main()
