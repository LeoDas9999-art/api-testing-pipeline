
import pytest  # type: ignore[import-not-found]


@pytest.mark.post
def test_create_post_returns_201(api_session, base_url, sample_post_payload):
    response = api_session.post(f"{base_url}/posts", json=sample_post_payload)
    assert response.status_code == 201
