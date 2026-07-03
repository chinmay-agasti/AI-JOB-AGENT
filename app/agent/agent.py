import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStdio

from app.agent.prompts import SYSTEM_PROMPT
from app.config.settings import OPENAI_MODEL


class JobAgent:

    async def run(self, query: str):

        async with MCPServerStdio(
            params={
                "command": sys.executable,
                "args": ["-m", "mcp_server.server"],
            }
        ) as server:

            agent = Agent(
                name="Job Agent",
                instructions=SYSTEM_PROMPT,
                model=OPENAI_MODEL,
                mcp_servers=[server],
            )

            result = await Runner.run(agent, query)

            return result.final_output


job_agent = JobAgent()