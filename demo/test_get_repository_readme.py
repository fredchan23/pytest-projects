"""
Test for: GET /repos/{owner}/{repo}/readme
Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#get-a-repository-readme
"""
from assertions import assert_status, assert_json_keys


class TestGetRepositoryReadme:

    def test_get_repository_readme_returns_metadata(self, api_session, target_user, target_repo):
        """Fetch README metadata and validate required fields."""
        response = api_session.get(
            f"https://api.github.com/repos/{target_user}/{target_repo}/readme"
        )
        assert_status(response, 200)

        data = response.json()
        assert_json_keys(data, ["name", "path", "sha", "size", "type", "content", "encoding"])
        assert data["type"] == "file"
        assert data["encoding"] in {"base64", "utf-8"}
