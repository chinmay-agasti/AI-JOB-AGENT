from mcp_server.tools import search_jobs

response = search_jobs(
    search_term="Python Developer",
    location="Bangalore",
    results_wanted=2,
)

print(response)