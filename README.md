# Job Search Assistant

An LLM-based assistant for job searching. The first version scores how well a CV matches a job description.

**Status:** in development

## Roadmap
**Version 1**
- [x] Project setup
- [x] Read a CV from PDF or Word
- [ ] Score the match against a job description

**Later**
- [ ] Save and track jobs
- [ ] Find new jobs daily
- [ ] Telegram notifications
- [ ] Draft a tailored CV and cover letter


## Setup (Windows)
```powershell
git clone https://github.com/YOUR_USERNAME/job-match-assistant.git
cd job-match-assistant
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

**Limitations**
- Only text is read. Skill levels shown as circles, bars, or icons are lost.
- The score is an LLM's opinion, not a hiring probability, and can vary between runs.

## Privacy
`data/` and `.env` are not uploaded to GitHub. The CV and job text are sent to the Gemini API, and Google may use free-tier data to improve its products. Remove personal details first.


## Run
Put your CV in `data/`, then:
```powershell
.venv\Scripts\python -m job_assistant data\cv.pdf
```
This prints the text extracted from the CV. Supported formats: `.pdf` and `.docx`. Scanned PDFs are not supported.