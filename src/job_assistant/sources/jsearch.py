"""Search for jobs with the JSearch API (Google for Jobs)."""

import os

import requests

from job_assistant import config
from job_assistant.job import Job


def search(text):
    url = "https://api.openwebninja.com/jsearch/search-v2"
    headers = {"x-api-key": os.getenv("JSEARCH_API_KEY")}
    params = {
        "query": f"{text} in {config.LOCATION or config.COUNTRY_NAME}",
        "country": config.COUNTRY,
        "date_posted": config.JSEARCH_DATE,
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=60)
    except requests.RequestException:
        raise RuntimeError("Could not reach JSearch.") from None
    if response.status_code != 200:
        raise RuntimeError(f"JSearch returned error {response.status_code}.")

    return [to_job(item) for item in response.json()["data"]["jobs"]]


def to_job(item):
    return Job(
        source=f"jsearch, {item.get('job_publisher') or 'unknown'}",
        title=item["job_title"],
        company=item.get("employer_name") or "unknown",
        location=item.get("job_location") or "unknown",
        date=(item.get("job_posted_at_datetime_utc") or "unknown")[:10],
        url=item["job_apply_link"],
        description=item.get("job_description") or "",
    )
