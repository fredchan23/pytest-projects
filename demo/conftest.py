import pytest
import requests
import os
from dotenv import load_dotenv

load_dotenv()


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
BASE_URL = "https://api.github.com"
API_VERSION = "2022-11-28"


# ---------------------------------------------------------------------------
# Session-scoped fixtures (created once per test run)
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def github_token():
    """Read PAT from .env. Tests that require auth will skip if missing."""
    return os.getenv("GITHUB_TOKEN")


@pytest.fixture(scope="session")
def headers(github_token):
    """Standard GitHub API headers. Includes auth if token is present."""
    h = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": API_VERSION,
    }
    if github_token:
        h["Authorization"] = f"Bearer {github_token}"
    return h


@pytest.fixture(scope="session")
def api_session(headers):
    """Reusable requests.Session with GitHub headers pre-set."""
    session = requests.Session()
    session.headers.update(headers)
    yield session
    session.close()


# ---------------------------------------------------------------------------
# Test-data fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def target_user():
    return os.getenv("GITHUB_TARGET_USER", "octocat")


@pytest.fixture(scope="session")
def target_repo():
    return os.getenv("GITHUB_TARGET_REPO", "Hello-World")


# ---------------------------------------------------------------------------
# Helper: require auth or skip
# ---------------------------------------------------------------------------

@pytest.fixture
def require_auth(github_token):
    if not github_token:
        pytest.skip("GITHUB_TOKEN not set — skipping authenticated test")
