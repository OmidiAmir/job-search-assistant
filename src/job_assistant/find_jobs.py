"""Find jobs and print them: python -m job_assistant.find_jobs"""

from dotenv import load_dotenv

from job_assistant.searches import load_searches
from job_assistant.sources import adzuna


def main():
    load_dotenv()

    searches = load_searches()
    if not searches:
        print("No searches found. First run: python -m job_assistant.searches <cv file>")

    for text in searches:
        print(f"\n=== {text} ===")
        try:
            jobs = adzuna.search(text)
        except RuntimeError as error:
            print(error)
            continue

        print(f"{len(jobs)} jobs found")
        for job in jobs:
            print(f"\n- {job.title} | {job.company} | {job.location} | {job.date}")
            print(f"  Description: {len(job.description)} characters")
            print(f"  {job.url}")


if __name__ == "__main__":
    main()