"""Command-line entry point: python -m job_assistant <cv file> <job file>"""

import argparse
from pathlib import Path

from dotenv import load_dotenv

from job_assistant.cv_reader import read_cv
from job_assistant.matcher import score_match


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

    result = score_match(cv, job)

    print(f"\nScore: {result.score}/100")
    print(f"\n{result.summary}")
    print("\nMatches:")
    for match in result.matches:
        print(f"  + {match}")
    print("\nGaps:")
    for gap in result.gaps:
        print(f"  - {gap}")


if __name__ == "__main__":
    main()