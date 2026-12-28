"""Command-line entry point: python -m job_assistant <cv file> <job file>"""

import argparse
from pathlib import Path

from dotenv import load_dotenv

from job_assistant.cv_reader import read_cv
from job_assistant.matcher import calculate_score, match_job
from job_assistant.storage import save_job


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(prog="job_assistant")
    parser.add_argument("cv", help="path to your CV (.pdf or .docx)")
    parser.add_argument("job", help="path to the job description (.txt)")
    args = parser.parse_args()

    try:
        cv = read_cv(args.cv)
        job = Path(args.job).read_text(encoding="utf-8")
    except (ValueError, OSError) as error:
        parser.error(str(error))

    if not job.strip():
        parser.error("The job description file is empty.")

    result = match_job(cv, job)
    score = calculate_score(result.requirements)

    if score is None:
        print("\nScore: not available (no core or asset requirements found)")
    else:
        print(f"\nScore: {score}/100")
    print(f"\n{result.summary}")

    for kind in ("core", "asset", "soft"):
        print(f"\n{kind.upper()}")
        for r in result.requirements:
            if r.kind == kind:
                print(f"  [{r.status}] {r.name}: {r.evidence}")

    saved = save_job(job, result.title, result.company, score)
    print(f"\nSaved as {saved['id']} (status: {saved['status']})")


if __name__ == "__main__":
    main()