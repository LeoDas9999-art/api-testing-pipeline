"""
Tests for DELETE endpoints.
"""
import pytest


@pytest.mark.delete
def test_delete_post_returns_200(api_session, base_url):
    response = api_session.delete(f"{base_url}/posts/1")
    assert response.status_code == 200


@pytest.mark.delete
def test_delete_post_returns_empty_body(api_session, base_url):
    """JSONPlaceholder responds to a successful delete with an empty JSON object."""
    response = api_session.delete(f"{base_url}/posts/1")
    assert response.json() == {}


@pytest.mark.delete
def test_delete_nonexistent_post_still_returns_200(api_session, base_url):
    """
    Documents the mock API's lenient behavior: deleting an ID that doesn't
    exist still returns 200 rather than 404. Worth calling out explicitly
    when explaining this suite, since a real API would likely differ.
    """
    response = api_session.delete(f"{base_url}/posts/99999")
    assert response.status_code == 200
