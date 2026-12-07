"""HTTP API for the fresher job feed."""
import os
from pathlib import Path
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")
DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"


@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs", "endpoint": "/jobs?city=Pune&q=analyst"}


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    """Return matching jobs as JSON sorted newest first."""
    jobs = load(DATA_PATH)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
