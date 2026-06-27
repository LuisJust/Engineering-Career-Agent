# Engineering Career Agent

Engineering Career Agent is a personal AI-assisted job search tool focused on mechanical, production, maintenance, manufacturing, and industrial engineering roles.

It collects jobs from multiple sources, filters them with a rule engine, scores relevant opportunities with an LLM recruiter, stores results in SQLite, and provides a Streamlit dashboard to review jobs, track status, save expected salary, and generate tailored CVs.

## Screenshot

![Engineering Career Agent Dashboard](assets/dashboard.png)

## Current status

This is a working personal MVP. It is designed to be useful first and polished second.

## Features

- Multi-source job collection
  - Arbeitnow
  - Greenhouse
- Configurable company list
- Candidate DNA profile
- Rule-based job filtering
- GPT-based job scoring
- SQLite persistence
- Streamlit dashboard
- Job status tracking
- Expected salary tracking
- One-click tailored CV generation in Markdown

## Project structure

```text
engineering-career-agent/
├── agents/          # Scout, recruiter and CV generation agents
├── collectors/      # Job source collectors
├── config/          # Settings and source configuration
├── core/            # Rule engine and core filtering logic
├── data/            # Private candidate data
├── database/        # SQLite access layer
├── frontend/        # Streamlit dashboard
├── output/          # Generated CVs (ignored by git)
├── utils/           # Shared helpers
├── app.py           # Recruiter runner
├── healthcheck.py   # Local installation check
└── requirements.txt
```

## Setup

Create and activate a virtual environment if desired, then install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file based on `.env.example`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```


Prepare private candidate files by copying the examples:

```bash
copy data\profile.example.json data\profile.json
copy data\candidate_dna.example.json data\candidate_dna.json
copy data\cv_master.example.txt data\cv_master.txt
```

Then edit those files with your real information.

Run the health check:

```bash
python healthcheck.py
```

## Usage

Collect jobs:

```bash
python -c "from agents.scout_agent import run_scout; print(run_scout())"
```

Score jobs with the recruiter agent:

```bash
python app.py
```

Launch the dashboard:

```bash
python -m streamlit run frontend/dashboard.py
```

## Privacy notes

Do not commit private files such as:

- `.env`
- `career_agent.db`
- generated CVs in `output/`
- private CV/profile data. The private files in `data/` are ignored by `.gitignore`; commit only the `.example` files.

## Success metric

Success is not measured by applications sent. Success is measured by interviews and offers received.
