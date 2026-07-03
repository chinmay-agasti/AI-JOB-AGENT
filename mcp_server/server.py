import logging

logging.basicConfig(
    filename="mcp_server.log",
    level=logging.DEBUG,
)

from mcp.server.fastmcp import FastMCP
from mcp_server.tools import search_jobs

mcp = FastMCP("JobSpy MCP Server")


@mcp.tool()
def search_jobs_tool(
    search_term: str,
    location: str = "India",
    results_wanted: int = 10,
):
    return search_jobs(
        search_term,
        location,
        results_wanted,
    )


if __name__ == "__main__":
    mcp.run()