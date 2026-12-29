"""Find jobs and print them: python -m job_assistant.find_jobs"""

from statistics import median

from dotenv import load_dotenv

from job_assistant.searches import load_searches
from job_assistant.sources import adzuna, jsearch

SOURCES = {"Adzuna": adzuna, "JSearch": jsearch}


def find_jobs(source, searches):
    jobs = []
    for text in searches:
        try:
            found = source.search(text)
        except RuntimeError as error:
            print(f"  {text}: {error}")
            continue
        print(f"  {text}: {len(found)} jobs")
        jobs.extend(found)
    return jobs


def main():
    load_dotenv()

    searches = load_searches()
    if not searches:
        print("No searches found. First run: python -m job_assistant.searches <cv file>")
        return

    for name, source in SOURCES.items():
        print(f"\n=== {name} ===")
        jobs = find_jobs(source, searches)

        for job in jobs:
            print(f"\n- {job.title} | {job.company} | {job.location} | {job.date}")
            print(f"  {job.source} | {len(job.description)} characters")
            print(f"  {job.url}")

        if jobs:
            length = median(len(job.description) for job in jobs)
            print(f"\n{name}: {len(jobs)} jobs, median description {length:.0f} characters")


if __name__ == "__main__":
    main()