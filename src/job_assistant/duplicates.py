"""Recognize the same job posted several times."""

import re

COMPANY_ENDINGS = {"inc", "ltd", "llc", "corp", "gmbh"}


def job_key(title, company):
    words = re.findall(r"\w+", f"{title} {company}".lower())
    return " ".join(word for word in words if word not in COMPANY_ENDINGS)


def remove_duplicates(jobs, known_keys):
    best = {}
    for job in jobs:
        key = job_key(job.title, job.company)
        if key in known_keys:
            continue
        # Keep the copy with the longest description.
        if key not in best or len(job.description) > len(best[key].description):
            best[key] = job
    return list(best.values())