"""Application configuration.

These values are intentionally hardcoded for the CPS 310 security ICA.
Students should replace this approach with environment-based configuration.
"""

"""Application configuration loaded from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()

EVENT_API_KEY = os.getenv("EVENT_API_KEY")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
