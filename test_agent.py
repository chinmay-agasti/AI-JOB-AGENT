import asyncio

from app.agent.agent import job_agent


async def main():

    response = await job_agent.run(
        "Find 3 Python Developer jobs in Bangalore"
    )

    print(response)


if __name__ == "__main__":
    asyncio.run(main())