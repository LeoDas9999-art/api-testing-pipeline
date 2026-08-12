import pytest


@pytest.mark.smoke
@pytest.mark.get
def test_get_all_posts_returns_200(api_session, base_url):
    response = api_session.get(f"{base_url}/posts")
    assert response.status_code == 200


@pytest.mark.get
def test_get_nonexistent_post_returns_404(api_session, base_url):
    response = api_session.get(f"{base_url}/posts/99999")
    assert response.status_code == 404