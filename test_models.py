from app.models.job_models import JobSearchRequest

request = JobSearchRequest(
    search_term="AI Engineer",
    location="Bangalore",
)

print(request)