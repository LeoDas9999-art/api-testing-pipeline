import pytest


@pytest.mark.delete
def test_delete_post_returns_200(api_session, base_url):
    response = api_session.delete(f"{base_url}/posts/1")
    assert response.status_code == 200