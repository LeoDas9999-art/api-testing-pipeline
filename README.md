# API Testing Pipeline

A ready-to-run API test automation project built with **Python**, **pytest**, and **requests**, wired up with a **GitHub Actions** CI/CD pipeline. Tests run against the free [JSONPlaceholder](https://jsonplaceholder.typicode.com) mock REST API, covering GET, POST, PUT/PATCH, and DELETE requests.

## Project Structure

```
api-testing-pipeline/
├── .github/
│   └── workflows/
│       └── ci.yml                  # GitHub Actions workflow — runs tests on push/PR
├── tests/
│   ├── __init__.py
│   ├── conftest.py                 # Shared fixtures (base URL, session, sample payloads)
│   ├── test_get_requests.py        # GET endpoint tests
│   ├── test_post_requests.py       # POST endpoint tests
│   ├── test_put_patch_requests.py  # PUT and PATCH endpoint tests
│   └── test_delete_requests.py     # DELETE endpoint tests
├── .gitignore
├── pytest.ini                      # pytest configuration and markers
├── requirements.txt                # Python dependencies
└── README.md
```

## What's Being Tested

The suite targets `https://jsonplaceholder.typicode.com`, a free fake REST API commonly used for testing and prototyping. It doesn't require an API key and is safe to hit repeatedly since it doesn't persist data.

| Test file | HTTP method | What it checks |
|---|---|---|
| `test_get_requests.py` | GET | Status codes, response structure, filtering, nested resources, headers |
| `test_post_requests.py` | POST | Resource creation, status codes, echoed payload data |
| `test_put_patch_requests.py` | PUT / PATCH | Full vs. partial resource updates |
| `test_delete_requests.py` | DELETE | Deletion status codes and response body |

#1
## Prerequisites

- Python 3.9 or later
- pip

## Setup

1. **Clone the repository** (or download this folder):
   ```bash
   git clone <your-repo-url>
   cd api-testing-pipeline
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv

   # macOS / Linux
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Tests

Run the full suite:
```bash
pytest
```

Run a specific test file:
```bash
pytest tests/test_get_requests.py
```

Run tests by marker (defined in `pytest.ini`):
```bash
pytest -m get          # only GET tests
pytest -m post         # only POST tests
pytest -m smoke        # quick smoke checks
```

Run with more verbose output or stop at the first failure:
```bash
pytest -v
pytest -x
```

After running, an HTML report is generated automatically at `report.html` (configured via `pytest-html` in `pytest.ini`). Open it in a browser to see a readable pass/fail summary.

## Continuous Integration

The `.github/workflows/ci.yml` workflow automatically runs the full test suite whenever code is:
- **Pushed** to the `main` branch
- **Submitted in a pull request** targeting `main`

It can also be triggered manually from the **Actions** tab in GitHub (`workflow_dispatch`).

Each CI run:
1. Checks out the repository
2. Sets up Python 3.11
3. Installs dependencies from `requirements.txt`
4. Runs `pytest`
5. Uploads the generated `report.html` as a downloadable build artifact, even if tests fail

To see it in action: push this project to a GitHub repository, then check the **Actions** tab.

## Configuration Notes

- `pytest.ini` defines custom markers (`get`, `post`, `put`, `delete`, `smoke`, `regression`) so tests can be run selectively.
- `conftest.py` centralizes shared fixtures — the base URL, a reusable `requests.Session`, and sample payloads — so individual test files stay focused on assertions rather than setup.
- Because JSONPlaceholder is a mock API, some tests explicitly document its lenient behavior (e.g., it returns success for updates/deletes on IDs that don't really exist). These notes are there so the behavior isn't mistaken for a real bug when adapting this suite to a production API.

## Adapting This Project to a Real API

To point this suite at a different API:
1. Update `BASE_URL` in `tests/conftest.py`.
2. Add authentication headers (API keys, bearer tokens, etc.) to the `api_session` fixture — consider loading secrets from a `.env` file with `python-dotenv` (already included in `requirements.txt`) rather than hardcoding them.
3. Adjust assertions to match the real API's actual response codes and error behavior (a real API will likely return `404`/`400` where JSONPlaceholder is more forgiving).
4. Store any required secrets as **GitHub Actions secrets** and reference them in `ci.yml` under `env:` instead of committing them to the repo.
