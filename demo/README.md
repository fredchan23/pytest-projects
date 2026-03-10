# GitHub REST API — pytest Framework

API under test: `https://api.github.com/repos` (v2022-11-28)

## Project Structure

```
github_api_pytest/
├── conftest.py                  # Shared fixtures (session, headers, auth)
├── pytest.ini                   # pytest config + HTML report
├── requirements.txt
├── .env.example                 # Copy to .env and fill in your token
├── utils/
│   └── assertions.py            # Reusable assertion helpers
└── tests/
    ├── test_get_repository.py   # GET /repos/{owner}/{repo}
    ├── test_list_user_repos.py  # GET /users/{username}/repos
    └── test_auth_repos.py       # Authenticated endpoints (/user/repos)
```

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env: add your GITHUB_TOKEN and optionally change target user/repo

# 3. Run all tests
pytest

# 4. Run only public (no-auth) tests
pytest tests/test_get_repository.py tests/test_list_user_repos.py

# 5. Run a specific test by name
pytest -k "test_get_public_repo_returns_200"
```

## Test Report

After each run, an HTML report is generated at `reports/report.html`.

## Notes

- `GITHUB_TOKEN` is optional for public endpoint tests.
- Authenticated tests auto-skip when token is absent.
- Default target: `octocat/Hello-World` (a well-known public repo).
- Rate limit for unauthenticated requests: 60/hour. With a token: 5000/hour.
