"""
Tests for: GET /repos/{owner}/{repo}
Docs: https://docs.github.com/en/rest/repos/repos?apiVersion=2022-11-28#get-a-repository
"""
import pytest
from assertions import assert_status, assert_json_keys


# Required fields GitHub guarantees in every repo response
REPO_REQUIRED_FIELDS = [
    "id", "name", "full_name", "private", "owner",
    "html_url", "description", "fork", "url",
    "forks_count", "stargazers_count", "watchers_count",
    "default_branch", "visibility",
]


class TestGetRepository:

    def test_get_public_repo_returns_200(self, api_session, target_user, target_repo):
        """Happy path: fetching a known public repo returns 200."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}"
        )
        assert_status(response, 200)

    def test_get_public_repo_response_schema(self, api_session, target_user, target_repo):
        """Response body contains all required fields."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}"
        )
        assert_status(response, 200)
        data = response.json()
        assert_json_keys(data, REPO_REQUIRED_FIELDS)

    def test_get_public_repo_name_matches(self, api_session, target_user, target_repo):
        """Returned repo name matches the requested repo."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}"
        )
        data = response.json()
        assert data["name"] == target_repo
        assert data["owner"]["login"] == target_user

    def test_get_nonexistent_repo_returns_404(self, api_session, target_user):
        """Requesting a repo that does not exist returns 404."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/this-repo-does-not-exist-xyz"
        )
        assert_status(response, 404)

    def test_get_repo_content_type_header(self, api_session, target_user, target_repo):
        """Response Content-Type should be JSON."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}"
        )
        assert "application/json" in response.headers.get("Content-Type", "")

    def test_get_repo_owner_object_schema(self, api_session, target_user, target_repo):
        """Nested owner object should contain login, id, and type fields."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}"
        )
        owner = response.json().get("owner", {})
        assert_json_keys(owner, ["login", "id", "type", "html_url"])
