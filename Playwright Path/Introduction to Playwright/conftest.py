import os

import pytest
from dotenv import load_dotenv

# Load variables from the local .env file, if it exists.
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://playwright.dev/")
TODOMVC_URL = os.getenv(
    "TODOMVC_URL",
    "https://demo.playwright.dev/todomvc/"
)


@pytest.fixture
def base_url():
    """Provide the website URL to tests that request the base_url fixture."""
    return BASE_URL


@pytest.fixture
def todomvc_url():
    """Provide the TodoMVC demo URL to tests that request this fixture."""
    return TODOMVC_URL
