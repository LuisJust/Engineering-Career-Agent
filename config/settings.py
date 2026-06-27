from pathlib import Path

# Project root
ROOT = Path(__file__).resolve().parent.parent

# Data files
DATA_DIR = ROOT / "data"
PROFILE_PATH = DATA_DIR / "profile.json"
DNA_PATH = DATA_DIR / "candidate_dna.json"
CV_MASTER_PATH = DATA_DIR / "cv_master.txt"

# Configuration files
CONFIG_DIR = ROOT / "config"
COMPANIES_PATH = CONFIG_DIR / "companies.json"

# Generated files
OUTPUT_DIR = ROOT / "output"

# Local database
DATABASE_PATH = ROOT / "career_agent.db"
