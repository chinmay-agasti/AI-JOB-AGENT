"""
OpenAI Client

This module creates a reusable OpenAI client
for the AI Job Agent.
"""

from openai import OpenAI
from openai import OpenAIError

from app.config.settings import (
    OPENAI_API_KEY,
    OPENAI_MODEL,
    OPENAI_TEMPERATURE,
)


class OpenAIClient:
    """
    Wrapper around the OpenAI SDK.
    """

    def __init__(self):
        """
        Initialize the OpenAI client.
        """

        if not OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found in .env file."
            )

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
        )

        self.model = OPENAI_MODEL
        self.temperature = OPENAI_TEMPERATURE

    def chat(self, prompt: str) -> str:
        """
        Send a prompt to the OpenAI model.

        Parameters
        ----------
        prompt : str
            User input.

        Returns
        -------
        str
            Model response.
        """

        try:
            response = self.client.responses.create(
                model=self.model,
                input=prompt,
            )

            return response.output_text

        except OpenAIError as e:
            print(f"OpenAI Error: {e}")
            return ""

        except Exception as e:
            print(f"Unexpected Error: {e}")
            return ""


# Singleton instance
openai_client = OpenAIClient()