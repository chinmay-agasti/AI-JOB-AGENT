"""
JobSpy Adapter

This module isolates our project from the JobSpy library.
Only this file should directly call JobSpy.
"""

from jobspy import scrape_jobs

import pandas as pd

from app.models.job_models import JobSearchRequest


class JobSpyAdapter:
    """
    Adapter around the JobSpy library.
    """

    def search_jobs(
        self,
        request: JobSearchRequest,
    ) -> pd.DataFrame:
        """
        Search jobs using JobSpy.

        Parameters
        ----------
        request : JobSearchRequest

        Returns
        -------
        pandas.DataFrame
        """

        jobs = scrape_jobs(
            site_name=request.site_name,
            search_term=request.search_term,
            location=request.location,
            results_wanted=request.results_wanted,
            hours_old=request.hours_old,
            country_indeed=request.country,
        )

        return jobs


# Singleton instance
jobspy_adapter = JobSpyAdapter()