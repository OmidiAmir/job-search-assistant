"""Search for jobs with the Adzuna API."""

import os

import requests

from job_assistant import config
from job_assistant.job import Job


def search(text):
    url = f"https://api.adzuna.com/v1/api/jobs/{config.COUNTRY}/search/1"
    params = {
        "app_id": os.getenv("ADZUNA_APP_ID"),
        "app_key": os.getenv("ADZUNA_APP_KEY"),
        "what": text,
        "where": config.LOCATION,
        "max_days_old": config.MAX_DAYS_OLD,
        "results_per_page": config.RESULTS_PER_SEARCH,
    }

    # Error messages from requests contain the URL, and so the key. Hide them.
    try:
        response = requests.get(url, params=params, timeout=30)
    except requests.RequestException:
        raise RuntimeError("Could not reach Adzuna.") from None
    if response.status_code != 200:
        raise RuntimeError(f"Adzuna returned error {response.status_code}.")

    return [to_job(item) for item in response.json()["results"]]


def to_job(item):
    return Job(
        source="adzuna",
        title=item["title"],
        company=item.get("company", {}).get("display_name", "unknown"),
        location=item.get("location", {}).get("display_name", "unknown"),
        date=item["created"][:10],
        url=item["redirect_url"],
        description=item["description"],
    )