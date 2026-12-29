"""Job search settings. Edit these to change what the assistant looks for."""

COUNTRY = "ca"
COUNTRY_NAME = "Canada"
LOCATION = ""  # for example "Montréal"; empty means the whole country
MAX_DAYS_OLD = 14  # Adzuna only
RESULTS_PER_SEARCH = 20  # Adzuna only
JSEARCH_DATE = "week"  # today, 3days, week, month, or all

MIN_DESCRIPTION = 1000  # shorter descriptions are not scored
MAX_SCORED = 20  # jobs scored in one run
PAUSE_SECONDS = 5  # between LLM calls, to respect the free limits
MIN_SCORE = 60  # jobs at or above this score are shown as good matches