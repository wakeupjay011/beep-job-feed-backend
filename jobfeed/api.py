
from pathlib import Path

from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Search API")

# Load job data from the project's data folder
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
JOBS = load(DATA_PATH)


@app.get("/")
def home():
    return {"message": "Beep Job Search API is running"}


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    results = search(
        JOBS,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "total": len(results),
        "jobs": results
    }
