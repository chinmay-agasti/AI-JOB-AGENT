"""
MCP Tools

Expose JobSpy functionality
to AI Agents.
"""

from app.models.job_models import (
    JobSearchRequest,
)

from mcp_server.jobspy_service import (
    jobspy_service,
)


def search_jobs(
    search_term: str,
    location: str = "India",
    results_wanted: int = 10,
):
    """
    Search jobs using JobSpy.
    """

    request = JobSearchRequest(
        search_term=search_term,
        location=location,
        results_wanted=results_wanted,
    )

    response = jobspy_service.search_jobs(
        request
    )

    return response.model_dump()