"""
JobSpy Service

Business logic layer for the JobSpy MCP Server.
"""

from app.adapters.jobspy_adapter import jobspy_adapter
from app.models.job_models import (
    JobSearchRequest,
    JobSearchResponse,
)

from mcp_server.formatter import formatter


import sqlite3
import logging
from app.config.settings import BASE_DIR

class JobSpyService:
    """
    Service layer for job searching.
    """

    def search_jobs(
        self,
        request: JobSearchRequest,
    ) -> JobSearchResponse:

        # Step 1
        dataframe = jobspy_adapter.search_jobs(request)

        # Save results to Excel and SQLite if data was found
        if dataframe is not None and not dataframe.empty:
            try:
                df_to_save = dataframe.copy()
                
                # Convert list/dict/object columns to strings to prevent writing issues
                for col in df_to_save.columns:
                    if df_to_save[col].apply(lambda x: isinstance(x, (list, dict))).any():
                        df_to_save[col] = df_to_save[col].astype(str)
                
                excel_path = BASE_DIR / "jobs.xlsx"
                db_path = BASE_DIR / "jobs.db"
                
                # 1. Save/Overwrite the latest search results to Excel
                df_to_save.to_excel(excel_path, index=False)
                
                # 2. Append results to the SQLite database
                with sqlite3.connect(db_path) as conn:
                    df_to_save.to_sql("jobs", conn, if_exists="append", index=False)
                
                logging.info(f"Successfully exported {len(df_to_save)} jobs to {excel_path} and {db_path}")
            except Exception as e:
                logging.error(f"Failed to export jobs to Excel/SQLite: {e}", exc_info=True)

        # Step 2
        response = formatter.format_jobs(dataframe)

        return response


jobspy_service = JobSpyService()