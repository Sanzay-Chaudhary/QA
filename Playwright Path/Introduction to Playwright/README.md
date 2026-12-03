# Introduction to Playwright — Python Edition

A Python learning project based on the concepts and exercises in Renata Andrade's
[Test Automation University: Introduction to Playwright](https://github.com/raptatinha/tau-introduction-to-playwright).

This is an independent Python adaptation for learning. The original course repository
uses TypeScript and Playwright Test. This project uses **Python + Playwright + Pytest**.

## What is included

- Basic browser tests: page title, navigation, Java documentation
- TodoMVC tests: add, complete, edit, counter, clear completed, persistence and filters
- Reusable helper functions
- Environment variables with `.env`
- Pytest configuration and markers
- Browser selection, parallel execution, retries, HTML reports, screenshots, videos and traces
- A GitHub Actions workflow for running tests in CI

## Requirements

- Python 3.10 or newer
- Git
- VS Code or another code editor

## 1. Create and activate a virtual environment

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies and browsers

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install
```

On Linux CI, use `playwright install --with-deps`.

## 3. Configure environment variables

Copy `.env.example` to `.env`.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

The `.env` file is ignored by Git. Do not put passwords or tokens in a committed file.

## 4. Run tests

```bash
pytest
```

Run one file:

```bash
pytest tests/test_basic.py
pytest tests/test_todo_mvc.py
```

Run only smoke tests:

```bash
pytest -m smoke
```

Run only TodoMVC tests:

```bash
pytest -m todo
```

Run in a visible browser:

```bash
pytest --headed
```

Choose browsers (the plugin accepts repeated `--browser` options):

```bash
pytest --browser chromium
pytest --browser chromium --browser firefox --browser webkit
```

Run tests in parallel (requires pytest-xdist):

```bash
pytest -n 2
```

Retry failures twice (requires pytest-rerunfailures):

```bash
pytest --reruns 2
```

Create an HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

Capture debugging artifacts:

```bash
pytest --tracing retain-on-failure --video retain-on-failure --screenshot only-on-failure
```

To view a trace:

```bash
playwright show-trace test-results/<trace-file>.zip
```

The exact output folder and trace filename are printed by the test run.

## Configuration mapping from the TypeScript course

| TypeScript Playwright Test | Python adaptation |
|---|---|
| `playwright.config.ts` | `pytest.ini`, `pyproject.toml`, `conftest.py` and pytest CLI options |
| `package.json` scripts | Terminal commands documented in this README |
| `test()` | `def test_...()` |
| `test.describe()` | Pytest test classes and markers |
| `test.beforeEach()` | Pytest fixtures |
| `test.afterEach()` | Fixture teardown after `yield` |
| `test.only()` | `pytest -k test_name` to select tests |
| `@smoke` title tag | `@pytest.mark.smoke` |
| `await` with async Playwright | Not needed with Playwright Python's Sync API |
| `getByRole()` | `get_by_role()` |
| `toHaveURL()` | `to_have_url()` |

There is no single Python file that replaces the TypeScript config exactly. Pytest and
the Playwright pytest plugin split those responsibilities across configuration,
fixtures and command-line options.

## Important learning note

The sample Java documentation test uses the current Playwright documentation website.
Websites can change their navigation labels or layout, so update its locator if the
documentation site changes.

Some TodoMVC assertions depend on the demo application's test IDs and local-storage
format. They are examples for learning and may need adjustment if the demo app changes.

## Course attribution

Course: Introduction to Playwright — Renata Andrade, Test Automation University.
Original course repository: https://github.com/raptatinha/tau-introduction-to-playwright

This Python project is an independent learning adaptation and is not an official
Python version of the course.
