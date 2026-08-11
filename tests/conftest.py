"""
Shared pytest fixtures for the API test suite.

Keeping fixtures here means every test file can reuse the same base URL,
session object, and sample payloads without repeating setup code.
"""
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the API under test. Session-scoped since it never changes."""
    return BASE_URL


@pytest.fixture(scope="session")
def api_session():
    """
    A shared requests.Session for the whole test run.

    Using a Session (instead of calling requests.get/post directly) reuses
    the underlying TCP connection, which makes the suite faster, and lets us
    set common headers once.
    """
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json; charset=UTF-8"})
    yield session
    session.close()


@pytest.fixture
def sample_post_payload():
    """A valid payload for creating a new 'post' resource."""
    return {
        "title": "Test Post Title",
        "body": "This is a test post created by the automated test suite.",
        "userId": 1,
    }


@pytest.fixture
def sample_post_update_payload():
    """A valid payload for updating an existing 'post' resource."""
    return {
        "id": 1,
        "title": "Updated Test Title",
        "body": "This body has been updated by an automated test.",
        "userId": 1,
    }
