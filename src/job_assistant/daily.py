"""Find new jobs, score them, and save them: python -m job_assistant.daily <cv file>"""

import argparse
import time

from dotenv import load_dotenv

from job_assistant import config
from job_assistant.cv_reader import read_cv
from job_assistant.duplicates import job_key, remove_duplicates
from job_assistant.find_jobs import SOURCES, find_jobs
from job_assistant.matcher import calculate_score, match_job
from job_assistant.searches import load_searches
from job_assistant.storage import load_jobs, save_job


def score_jobs(cv, jobs):
    results = []
    for number, job in enumerate(jobs, start=1):
        print(f"Scoring {number}/{len(jobs)}: {job.title} | {job.company}")
        text = f"{job.title}\n{job.company}\n{job.location}\n\n{job.description}"
        try:
            score = calculate_score(match_job(cv, text).requirements)
        except Exception as error:  # one failed job must not stop the others
            print(f"  Skipped, will retry next time: {str(error)[:150]}")
            continue
        finally:
            time.sleep(config.PAUSE_SECONDS)

        save_job(job.description, job.title, job.company, score, job.source, job.url)
        results.append((score or 0, job))
    return sorted(results, key=lambda result: result[0], reverse=True)


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(prog="job_assistant.daily")
    parser.add_argument("cv", help="path to your CV (.pdf or .docx)")
    args = parser.parse_args()

    try:
        cv = read_cv(args.cv)
    except ValueError as error:
        parser.error(str(error))

    searches = load_searches()
    if not searches:
        parser.error("No searches found. First run: python -m job_assistant.searches <cv file>")

    found = []
    for name, source in SOURCES.items():
        print(f"\n=== {name} ===")
        found.extend(find_jobs(source, searches))

    known_keys = {job_key(row["title"], row["company"]) for row in load_jobs().values()}
    new = remove_duplicates(found, known_keys)
    complete = [job for job in new if len(job.description) >= config.MIN_DESCRIPTION]
    print(f"\n{len(found)} found, {len(new)} new, {len(complete)} with a full description\n")

    results = score_jobs(cv, complete[: config.MAX_SCORED])

    print(f"\n=== Good matches ({config.MIN_SCORE} or more) ===")
    for score, job in results:
        if score >= config.MIN_SCORE:
            print(f"\n{score}/100 | {job.title} | {job.company} | {job.location}")
            print(f"  {job.url}")

    print(f"\n{len(results)} jobs scored and saved in data/jobs.csv")


if __name__ == "__main__":
    main()