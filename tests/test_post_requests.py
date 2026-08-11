"""
Tests for POST endpoints (resource creation).

Note: JSONPlaceholder is a fake/mock API. It accepts POST requests and
responds as though a resource was created (with a new id), but nothing is
actually persisted server-side. That's fine for practicing request/response
assertions, which is the point of this suite.
"""
import pytest  # type: ignore[import-not-found]


@pytest.mark.post
def test_create_post_returns_201(api_session, base_url, sample_post_payload):
    response = api_session.post(f"{base_url}/posts", json=sample_post_payload)
    assert response.status_code == 201


@pytest.mark.post
def test_create_post_echoes_submitted_data(api_session, base_url, sample_post_payload):
    response = api_session.post(f"{base_url}/posts", json=sample_post_payload)
    data = response.json()

    assert data["title"] == sample_post_payload["title"]
    assert data["body"] == sample_post_payload["body"]
    assert data["userId"] == sample_post_payload["userId"]


@pytest.mark.post
def test_create_post_assigns_new_id(api_session, base_url, sample_post_payload):
    response = api_session.post(f"{base_url}/posts", json=sample_post_payload)
    data = response.json()

    # The mock API always assigns id 101 to newly created posts
    assert "id" in data
    assert isinstance(data["id"], int)


@pytest.mark.post
def test_create_post_with_missing_fields_still_succeeds(api_session, base_url):
    """
    JSONPlaceholder doesn't enforce required fields, but this test documents
    that behavior explicitly rather than assuming it. Against a real API,
    this test would instead assert a 400 Bad Request.
    """
    response = api_session.post(f"{base_url}/posts", json={"title": "Only a title"})
    assert response.status_code == 201


@pytest.mark.post
def test_create_post_content_type_header(api_session, base_url, sample_post_payload):
    response = api_session.post(f"{base_url}/posts", json=sample_post_payload)
    assert "application/json" in response.headers["Content-Type"]
