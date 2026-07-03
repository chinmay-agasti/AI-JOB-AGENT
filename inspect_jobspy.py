from app.adapters.jobspy_adapter import jobspy_adapter
from app.models.job_models import JobSearchRequest

request = JobSearchRequest(
    search_term="Python Developer",
    location="Bangalore",
    results_wanted=1,
)

df = jobspy_adapter.search_jobs(request)

print(df.dtypes)

print("\n")

print(df.iloc[0].to_dict())