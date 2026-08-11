"""
Tests for GET endpoints.

GET requests should be read-only and idempotent, so these tests focus on:
- correct status codes
- correct response structure / data types
- correct data for a known resource
"""
import pytest


@pytest.mark.smoke
@pytest.mark.get
def test_get_all_posts_returns_200(api_session, base_url):
    response = api_session.get(f"{base_url}/posts")
    assert response.status_code == 200


@pytest.mark.get
def test_get_all_posts_returns_list(api_session, base_url):
    response = api_session.get(f"{base_url}/posts")
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 100  # JSONPlaceholder always returns 100 seed posts


@pytest.mark.get
def test_get_single_post_returns_correct_fields(api_session, base_url):
    response = api_session.get(f"{base_url}/posts/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    # Every post should have these four fields
    for field in ("userId", "id", "title", "body"):
        assert field in data


@pytest.mark.get
def test_get_nonexistent_post_returns_404(api_session, base_url):
    response = api_session.get(f"{base_url}/posts/99999")
    assert response.status_code == 404


@pytest.mark.get
def test_get_post_comments(api_session, base_url):
    """Nested resource check: comments belonging to a specific post."""
    response = api_session.get(f"{base_url}/posts/1/comments")
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data, list)
    assert all(comment["postId"] == 1 for comment in data)


@pytest.mark.get
def test_get_posts_filtered_by_user(api_session, base_url):
    """Query parameter check: ?userId=1 should only return that user's posts."""
    response = api_session.get(f"{base_url}/posts", params={"userId": 1})
    data = response.json()

    assert response.status_code == 200
    assert all(post["userId"] == 1 for post in data)


@pytest.mark.get
def test_get_response_headers_content_type(api_session, base_url):
    response = api_session.get(f"{base_url}/posts/1")
    assert "application/json" in response.headers["Content-Type"]
