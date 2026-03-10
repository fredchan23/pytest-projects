"""
Shared assertion helpers to keep test code concise and readable.
"""


def assert_status(response, expected_status: int):
    assert response.status_code == expected_status, (
        f"Expected HTTP {expected_status}, got {response.status_code}. "
        f"Body: {response.text[:300]}"
    )


def assert_json_keys(data: dict, required_keys: list):
    missing = [k for k in required_keys if k not in data]
    assert not missing, f"Response JSON missing keys: {missing}"


def assert_pagination_headers(response):
    """GitHub returns Link header for paginated endpoints."""
    # Only validate if there are multiple pages
    if "Link" in response.headers:
        assert "rel=" in response.headers["Link"]
