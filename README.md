# Job Search Assistant

An LLM-based assistant for job searching. The first version scores how well a CV matches a job description.

**Status:** in development

## Roadmap
**Version 1**
- [x] Project setup
- [x] Read a CV from PDF or Word
- [x] Score the match against a job description

**Later**
- [x] Save and track jobs
- [ ] Find new jobs daily
- [ ] Telegram notifications
- [ ] Draft a tailored CV and cover letter


## Setup (Windows)
```powershell
git clone https://github.com/OmidiAmir/job-search-assistant.git
cd job-search-assistant
python -m venv .venv
.venv\Scripts\python -m pip install -e .
```

## Run
1. Create a `.env` file containing `GOOGLE_API_KEY=your_key`.
2. Put your CV (`.pdf` or `.docx`) and the job description (`job.txt`) in `data/`.
3. Run:
```powershell
.venv\Scripts\python -m job_assistant data\cv.pdf data\job.txt
```

## Limitations
- Only text is read. Skill levels shown as circles, bars, or icons are lost.
- The LLM labels each requirement, and Python calculates the score: core requirements weigh 3, assets weigh 1, and soft skills are not scored. These weights are a design choice.
- The score is not a hiring probability. Labels can be wrong or vary between runs, so check the evidence.

## Privacy
`data/` and `.env` are not uploaded to GitHub. The CV and job text are sent to the Gemini API, and Google may use free-tier data to improve its products. Remove personal details first.

## Results
Each scored job is saved in `data/jobs.csv` with its date, title, company, score, and status. Edit the status by hand: `new`, `applied`, `interview`, or `rejected`.

## Find jobs
1. Add `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, and `JSEARCH_API_KEY` to `.env`.
2. Create the searches from your CV, then edit `data/searches.txt` if needed:
```powershell
.venv\Scripts\python -m job_assistant.searches data\cv.pdf
```
3. Find jobs. Country, location, and age are set in `src/job_assistant/config.py`:
```powershell
.venv\Scripts\python -m job_assistant.find_jobs
```

## Daily run
Finds new jobs, removes duplicates, scores those with a full description, and saves them:
```powershell
.venv\Scripts\python -m job_assistant.daily data\cv.pdf
```