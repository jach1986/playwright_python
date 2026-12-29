# playwright_python

End-to-end UI test automation with **Playwright** and **pytest** in Python, using the Page Object Model (POM), custom fixtures, data-driven tests and multiple environments.

## Application under test

| Type | Application |
| ---- | ----------- |
| UI / E2E | [Sauce Demo](https://www.saucedemo.com) |

## Tech stack

- [Python](https://www.python.org/) 3.13
- [Playwright for Python](https://playwright.dev/python/) 1.66
- [pytest](https://docs.pytest.org/) 9.2 with [pytest-playwright](https://playwright.dev/python/docs/test-runners)
- [pytest-html](https://pytest-html.readthedocs.io/) for HTML reports
- [python-dotenv](https://pypi.org/project/python-dotenv/) for environment configuration

## Project structure

```text
playwright_python/
├── data/
│   ├── invalid_login_cases.json   # Negative login cases (JSON)
│   ├── products.csv               # Expected product catalog
│   └── saucedemo_data.py          # Negative login cases as pytest.param
├── pages/
│   ├── base_page.py               # BasePage: open, start, URL and screenshot helpers
│   ├── login_page.py              # LoginPage
│   └── inventory_page.py          # InventoryPage: sort, add to cart, read prices
├── tests/                         # Test specs (see Test coverage)
├── utils/
│   ├── data_loader.py             # CSV generator and JSON case loader
│   └── ui_helpers.py              # Cart helpers, decorator and checkout data builder
├── .github/workflows/tests.yml    # CI pipeline
├── conftest.py                    # Environment loading and shared fixtures
├── pyproject.toml                 # pytest configuration
├── requirements.txt               # Pinned dependencies
└── .env.example                   # Environment variables template
```

## Prerequisites

- Python 3.13
- Git

## Installation

```powershell
git clone https://github.com/jach1986/playwright_python.git
cd playwright_python
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

On macOS or Linux, activate the virtual environment with `source .venv/bin/activate`.

## Configuration

Each environment reads its own file from the project root: `.env.dev`, `.env.staging` or `.env.prod`. Create the ones you need from `.env.example`:

```powershell
Copy-Item .env.example .env.prod
```

| Variable | Description |
| -------- | ----------- |
| `BASE_URL` | URL of the application under test |
| `IGNORE_HTTPS_ERRORS` | `true` to ignore HTTPS certificate errors |
| `STANDARD_USERNAME` | User the tests log in with |
| `STANDARD_PASSWORD` | Password for that user |

> **Note:** these `.env.*` files are listed in `.gitignore`. Sauce Demo shows its test credentials on its own login page.

## Running tests

The `TEST_ENV` variable selects the environment file. It defaults to `prod`.

| Command | Description |
| ------- | ----------- |
| `pytest` | Run all tests on Chromium, headless |
| `pytest --headed` | Run with a visible browser |
| `pytest --headed --slowmo 1000` | Visible browser, slowed down for debugging |
| `pytest tests/test_login.py` | Run a single file |
| `pytest -k checkout` | Run tests whose name matches `checkout` |
| `$env:TEST_ENV="staging"; pytest` | Run against `.env.staging` |

`TEST_ENV` stays set in the terminal until you close it or run `Remove-Item Env:TEST_ENV`.

## Pytest configuration (summary)

Defined in `pyproject.toml` and `conftest.py`:

- Browser: Chromium, verbose output
- Viewport 1920x1080, locale `en-US`
- `data-test` is the attribute used by `get_by_test_id`
- Traces are kept only for failed tests (`test-results/`)
- A self-contained HTML report is written to `reports/report.html`

### Fixtures (`conftest.py`)

| Fixture | Description |
| ------- | ----------- |
| `standard_user` | `(username, password)` read from the environment file |
| `logged_in_page` | Page that logs in through the UI before each test |
| `auth_state_path` | Logs in once per run and saves the session to `.auth/standard_user.json` |
| `log_page_storage` | New page that reuses the saved session and opens the inventory |

To open a failure trace:

```powershell
playwright show-trace test-results/<test-folder>/trace.zip
```

## Test coverage

34 tests:

| Spec | Tests | What it checks |
| ---- | ----: | -------------- |
| `test_login.py` | 3 | Successful login, unknown user and empty credentials |
| `test_login_smoke.py` | 3 | Smoke tests: successful login, locked out user and empty fields |
| `test_pom_saucedemo.py` | 11 | POM: negative login (Python and JSON data), add to cart, price sorting |
| `test_cart_helpers.py` | 2 | Cart helpers with `*args` / `**kwargs` and required postal code |
| `test_checkout.py` | 2 | Cart and checkout flows prepared by a decorator |
| `test_inventory_collections.py` | 3 | Sorting, duplicates and prices, using lists, sets and dicts |
| `test_inventory_collections_comprehension.py` | 3 | Sorting and prices using comprehensions |
| `test_inventory_collections_fixture.py` | 3 | Inventory checks with `logged_in_page` |
| `test_inventory_collections_storage_auth.py` | 3 | Inventory checks with a saved session |
| `test_inventory_collections_data_csv.py` | 1 | UI catalog against `data/products.csv` |

The `test_inventory_collections*` files repeat similar checks on purpose, to compare different Python techniques and login strategies.

## CI/CD

The [Tests workflow](.github/workflows/tests.yml) runs on every push to `main` (including merges), on pull requests to `main` and on demand:

1. Installs Python 3.13, the dependencies and Chromium
2. Creates `.env.prod` from the repository secrets
3. Runs the test suite
4. Uploads the HTML report and failure traces as `test-report` (kept 7 days)

Required repository secrets: `STANDARD_USERNAME` and `STANDARD_PASSWORD`.

## Project status and roadmap

Next steps:

- Use the page objects in the remaining specs
- Read credentials from the environment file in the POM specs and data files
