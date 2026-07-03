from app.adapters.jobspy_adapter import jobspy_adapter
from app.models.job_models import JobSearchRequest

from mcp_server.formatter import formatter


request = JobSearchRequest(

    search_term="Python Developer",

    location="Bangalore",

    results_wanted=2,

)

df = jobspy_adapter.search_jobs(request)

response = formatter.format_jobs(df)

print(response.model_dump_json(indent=4))