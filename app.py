"""Serve the fresher feed. Run from anywhere: uvicorn app:app --reload"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Fresher job feed")
# Load once. The path is next to this file, so the process cwd does not matter.
# load()'s default ("data/jobs.json") is unchanged for the tests.
JOBS = load(ROOT / "data" / "jobs.json")


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    """q is the role search box. It maps to search(..., role_contains=q)."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/")
def index():
    return FileResponse(ROOT / "static" / "index.html")
