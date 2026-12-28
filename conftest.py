import os
import re
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, Page, Playwright, expect

AUTH_FILE = Path(".auth/standard_user.json")


def pytest_configure() -> None:
    env = os.getenv("TEST_ENV", "prod").lower()
    env_file = Path(f".env.{env}")

    if not env_file.exists():
        raise FileNotFoundError(
            f"Unknown TEST_ENV='{env}': expected config file '{env_file}' not found."
        )

    # override=True: the file wins over variables already set in the terminal.
    load_dotenv(dotenv_path=env_file, override=True)


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in ("true", "1", "yes")



@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright) -> None:
    playwright.selectors.set_test_id_attribute("data-test")


# The URL always comes from BASE_URL in the .env.<env> file.
# Overrides the plugin fixture, which raises a deprecation warning on pytest 9.
@pytest.fixture(scope="session")
def base_url() -> str:
    return os.environ["BASE_URL"]


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    return {
        "viewport": {"width": 1920, "height": 1080},
        "locale": "en-US",
        "ignore_https_errors": _env_bool("IGNORE_HTTPS_ERRORS", default=False),
        **browser_context_args,
    }

@pytest.fixture(scope="session")
def standard_user() -> tuple[str, str]:
    """(username, password) from the .env.<env> file."""
    return os.environ["STANDARD_USERNAME"], os.environ["STANDARD_PASSWORD"]


@pytest.fixture
def logged_in_page(page: Page, standard_user: tuple[str, str]) -> Page:
    username, password = standard_user
    page.goto("/")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.get_by_text("Products")).to_be_visible()
    return page


@pytest.fixture(scope="session")
def auth_state_path(
    browser: Browser, base_url: str, standard_user: tuple[str, str]
) -> Path:
    """Log in once per test run and persist cookies + localStorage."""
    AUTH_FILE.parent.mkdir(parents=True, exist_ok=True)


    context = browser.new_context(
        base_url=base_url,
        ignore_https_errors=_env_bool("IGNORE_HTTPS_ERRORS", default=False),
    )
    try:
        page = context.new_page()
        username, password = standard_user
        page.goto("/")
        page.get_by_placeholder("Username").fill(username)
        page.get_by_placeholder("Password").fill(password)
        page.get_by_role("button", name="Login").click()
        expect(page).to_have_url(re.compile(r".*/inventory\.html"))
        expect(page.get_by_text("Products")).to_be_visible()

        context.storage_state(path=str(AUTH_FILE))
    finally:
        context.close()
    return AUTH_FILE

@pytest.fixture
def log_page_storage(new_context, auth_state_path: Path) -> Page:
    """Provide a fresh, pre-authenticated page with full tracing support."""
    context = new_context(storage_state=str(auth_state_path))
    page = context.new_page()
    page.goto("/inventory.html")
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.get_by_text("Products")).to_be_visible()
    return page





"""
When one test needs a different viewport or language 
without changing your global defaults, use the built-in 
@pytest.mark.browser_context_args marker in your test:

@pytest.mark.browser_context_args(
    viewport={"width": 390, "height": 844},
    locale="es-CO",
)
"""