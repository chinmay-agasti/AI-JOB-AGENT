from app.models.job_models import JobSearchRequest

from mcp_server.jobspy_service import (
    jobspy_service,
)

request = JobSearchRequest(
    search_term="AI Engineer",
    location="Bangalore",
    results_wanted=3,
)

response = jobspy_service.search_jobs(request)

print(response.model_dump_json(indent=4))