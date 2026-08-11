"""
Tests for PUT and PATCH endpoints (resource updates).

PUT replaces the whole resource; PATCH updates only the fields provided.
These tests cover both so the difference is clear when explaining the suite.
"""
import pytest


@pytest.mark.put
def test_put_update_post_returns_200(api_session, base_url, sample_post_update_payload):
    response = api_session.put(f"{base_url}/posts/1", json=sample_post_update_payload)
    assert response.status_code == 200


@pytest.mark.put
def test_put_update_post_returns_updated_fields(api_session, base_url, sample_post_update_payload):
    response = api_session.put(f"{base_url}/posts/1", json=sample_post_update_payload)
    data = response.json()

    assert data["title"] == sample_post_update_payload["title"]
    assert data["body"] == sample_post_update_payload["body"]


@pytest.mark.put
def test_patch_update_single_field(api_session, base_url):
    """PATCH should only change the field(s) sent, unlike PUT."""
    patch_payload = {"title": "Only the title changes"}
    response = api_session.patch(f"{base_url}/posts/1", json=patch_payload)
    data = response.json()

    assert response.status_code == 200
    assert data["title"] == patch_payload["title"]
    assert data["id"] == 1


@pytest.mark.put
def test_put_update_nonexistent_post(api_session, base_url, sample_post_update_payload):
    """
    JSONPlaceholder fakes success even for IDs that don't really exist.
    Documented here so the behavior isn't mistaken for a bug when comparing
    against a real API in the future.
    """
    response = api_session.put(f"{base_url}/posts/99999", json=sample_post_update_payload)
    assert response.status_code == 200
