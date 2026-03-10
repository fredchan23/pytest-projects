"""
Tests for: GET /users/{username}/repos
Docs: https://docs.github.com/en/rest/repos/repos?apiVersion=2022-11-28#list-repositories-for-a-user
"""
import pytest
from assertions import assert_status, assert_json_keys, assert_pagination_headers


class TestListUserRepositories:

    def test_list_user_repos_returns_200(self, api_session, target_user):
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos"
        )
        assert_status(response, 200)

    def test_list_user_repos_returns_list(self, api_session, target_user):
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos"
        )
        data = response.json()
        assert isinstance(data, list), "Expected a JSON array"

    def test_list_user_repos_each_item_has_required_fields(self, api_session, target_user):
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos"
        )
        data = response.json()
        assert len(data) > 0, "No repos returned — check target user"
        for repo in data:
            assert_json_keys(repo, ["id", "name", "full_name", "private", "owner"])

    def test_list_user_repos_pagination_per_page(self, api_session, target_user):
        """per_page param should limit number of results returned."""
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos",
            params={"per_page": 2}
        )
        assert_status(response, 200)
        data = response.json()
        assert len(data) <= 2

    def test_list_user_repos_sort_by_updated(self, api_session, target_user):
        """sort=updated should return repos in descending updated order by default."""
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos",
            params={"sort": "updated", "direction": "desc", "per_page": 5}
        )
        assert_status(response, 200)
        dates = [r["updated_at"] for r in response.json()]
        assert dates == sorted(dates, reverse=True), "Repos not sorted by updated_at desc"

    def test_list_nonexistent_user_repos_returns_404(self, api_session):
        response = api_session.get(
            "https://api.github.com/users/this-user-xyz-does-not-exist-99999/repos"
        )
        assert_status(response, 404)

    def test_list_user_repos_pagination_headers(self, api_session, target_user):
        """When there are multiple pages, GitHub returns a Link header."""
        response = api_session.get(
            f"https://api.github.com/users/{target_user}/repos",
            params={"per_page": 1}
        )
        assert_status(response, 200)
        assert_pagination_headers(response)
