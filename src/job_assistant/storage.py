"""Save scored jobs in a CSV file."""

import csv
import hashlib
from datetime import date
from pathlib import Path

JOBS_FILE = Path("data/jobs.csv")
FIELDS = ["id", "date", "title", "company", "score", "status", "source", "url"]


def make_id(job_text):
    return "job-" + hashlib.sha256(job_text.strip().encode("utf-8")).hexdigest()[:8]


def load_jobs():
    if not JOBS_FILE.exists():
        return {}
    with open(JOBS_FILE, newline="", encoding="utf-8-sig") as file:
        return {row["id"]: row for row in csv.DictReader(file)}


def save_job(job_text, title, company, score, source="manual", url=""):
    jobs = load_jobs()
    job_id = make_id(job_text)

    if job_id in jobs:
        jobs[job_id]["score"] = score
    else:
        jobs[job_id] = {
            "id": job_id,
            "date": date.today().isoformat(),
            "title": title,
            "company": company,
            "score": score,
            "status": "new",
            "source": source,
            "url": url,
        }

    with open(JOBS_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(jobs.values())
    return jobs[job_id]