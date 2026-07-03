from app.llm.openai_client import openai_client

response = openai_client.chat(
    "Say hello in one sentence."
)

print(response)