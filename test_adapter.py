from app.adapters.jobspy_adapter import jobspy_adapter
from app.models.job_models import JobSearchRequest

request = JobSearchRequest(
    search_term="Python Developer",
    location="Bangalore",
    results_wanted=5,
)

jobs = jobspy_adapter.search_jobs(request)

print(type(jobs))
print(jobs.head())