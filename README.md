# Playwright Python Test Automation Framework

UI and API test automation framework built with Playwright, Python and PyTest.
Tests run automatically on every push and pull request using GitHub Actions.

## Tech stack
- Python, PyTest, Playwright
- Page Object Model for UI tests
- API client layer using Playwright's APIRequestContext
- pytest-xdist (parallel runs), pytest-rerunfailures (retries)
- pytest-html reports, logging, failure screenshots/videos/traces
- GitHub Actions for CI

## Applications under test
- UI: https://www.saucedemo.com
- API: https://restful-booker.herokuapp.com

## Project structure
```
api/          API client classes
config/       environment settings (qa.env, settings.py)
pages/        Page Objects for the UI
tests/ui/     UI tests (login, checkout)
tests/api/    API tests (booking CRUD)
test_data/    JSON test data
utils/        logger, data loader, data generator
conftest.py   shared fixtures
pytest.ini    PyTest settings and markers
```

## Setup
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Running tests
```
python -m pytest                          # all tests
python -m pytest -m smoke                 # smoke tests only
python -m pytest -m api                   # API tests only
python -m pytest -n 4                     # 4 tests in parallel
python -m pytest --reruns 2               # retry failed tests twice
TEST_ENV=staging python -m pytest         # choose an environment
```

## Reports
- HTML report: `reports/report.html`
- Logs: `reports/logs/test_run.log`
- Failure screenshots, videos and traces: `reports/artifacts/`

## CI
The pipeline in `.github/workflows/tests.yml` runs on push to `main`, on pull
requests, and manually. Reports are uploaded as the `test-reports` artifact.
