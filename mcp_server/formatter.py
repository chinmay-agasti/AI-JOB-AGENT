"""
Formatter

Convert JobSpy DataFrame
into Pydantic models.
"""

import pandas as pd

from app.models.job_models import (
    Job,
    JobSearchResponse,
)


class JobFormatter:

    @staticmethod
    def format_jobs(df: pd.DataFrame):

        jobs = []

        for _, row in df.iterrows():

            data = {}

            for field in Job.model_fields.keys():

                value = row.get(field)

                if pd.isna(value):
                    value = None

                data[field] = value

            jobs.append(Job(**data))

        return JobSearchResponse(
            total_jobs=len(jobs),
            jobs=jobs,
        )


formatter = JobFormatter()