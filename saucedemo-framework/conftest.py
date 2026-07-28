"""
Central fixture file. Handles:
  - --env CLI option to switch qa/staging configs
  - browser/context/page lifecycle
  - auto screenshot on test failure
  - logged-in page fixture for tests that need to start past login
"""
import json
import os
import pytest
from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger(__name__)

CONFIG_DIR = os.path.join(os.path.dirname(__file__), "config", "environments")


def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="qa", help="qa | staging")


@pytest.fixture(scope="session")
def env_config(request):
    env = request.config.getoption("--env")
    path = os.path.join(CONFIG_DIR, f"{env}.json")
    with open(path, "r", encoding="utf-8") as f:
        config = json.load(f)
    logger.info(f"Loaded environment config: {env} -> {config['base_url']}")
    return config


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, env_config):
    browser_type = getattr(playwright_instance, env_config.get("browser", "chromium"))
    browser = browser_type.launch(
        headless=env_config.get("headless", True),
        slow_mo=env_config.get("slow_mo", 0),
    )
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser, env_config):
    context = browser.new_context(
        base_url=env_config["base_url"],
        viewport=env_config.get("viewport", {"width": 1366, "height": 768}),
    )
    context.set_default_timeout(env_config.get("default_timeout", 10000))
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def logged_in_page(page):
    """Starts the test already logged in as a standard user."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    page.wait_for_url("**/inventory.html")
    return page


# ---------- Auto screenshot on failure ----------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    if rep.when == "call" and rep.failed:
        page_fixture = item.funcargs.get("page") or item.funcargs.get("logged_in_page")
        if page_fixture:
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = f"reports/screenshots/{item.name}.png"
            try:
                page_fixture.screenshot(path=screenshot_path, full_page=True)
                logger.error(f"Test failed. Screenshot saved: {screenshot_path}")
            except Exception as e:
                logger.error(f"Could not capture screenshot: {e}")
