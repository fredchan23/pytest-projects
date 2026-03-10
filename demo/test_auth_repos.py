"""
Tests for authenticated endpoints:
  GET  /user/repos              — list repos for the authenticated user
  POST /user/repos              — create a repo  (skipped by default to avoid side effects)
  GET  /repos/{owner}/{repo}    — private repo access

These tests are skipped automatically when GITHUB_TOKEN is not set.
"""
import pytest
from assertions import assert_status, assert_json_keys


class TestAuthenticatedUserRepos:

    def test_list_authenticated_user_repos(self, api_session, require_auth):
        """GET /user/repos returns repos visible to the token owner."""
        response = api_session.get("https://api.github.com/user/repos")
        assert_status(response, 200)
        data = response.json()
        assert isinstance(data, list)

    def test_authenticated_repos_include_private_flag(self, api_session, require_auth):
        """Each repo in the list should declare its visibility."""
        response = api_session.get(
            "https://api.github.com/user/repos",
            params={"per_page": 5}
        )
        assert_status(response, 200)
        for repo in response.json():
            assert "private" in repo, "Missing 'private' field"
            assert isinstance(repo["private"], bool)

    def test_unauthenticated_request_to_user_repos_returns_401(self):
        """Calling /user/repos without a token should return 401."""
        import requests
        response = requests.get(
            "https://api.github.com/user/repos",
            headers={
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            }
        )
        assert_status(response, 401)
