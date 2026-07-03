"""
Application Configuration

This file loads all environment variables and stores
global configuration used across the project.
"""

from pathlib import Path
import os

from dotenv import load_dotenv

# --------------------------------------------------
# Project Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ENV_FILE = BASE_DIR / ".env"

# Load environment variables
load_dotenv(ENV_FILE)

# --------------------------------------------------
# OpenAI Configuration
# --------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

OPENAI_TEMPERATURE = float(
    os.getenv("OPENAI_TEMPERATURE", "0.2")
)

# --------------------------------------------------
# Job Search Configuration
# --------------------------------------------------

DEFAULT_COUNTRY = "India"

DEFAULT_RESULTS = 20

DEFAULT_HOURS_OLD = 72

DEFAULT_SITE_NAMES = [
    "linkedin",
    "indeed"
]

# --------------------------------------------------
# Logging
# --------------------------------------------------

LOG_LEVEL = "INFO"