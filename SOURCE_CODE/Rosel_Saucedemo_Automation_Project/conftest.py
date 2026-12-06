"""Shared pytest browser setup and failure screenshots."""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException

from config.config import HEADLESS
from utilities.helpers import save_screenshot


@pytest.fixture
def driver():
    """Start Chrome for one test and close it when the test is done."""
    chrome_options = Options()
    if HEADLESS:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1440,900")

    browser = webdriver.Chrome(options=chrome_options)
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a uniquely named screenshot if test setup or a test step fails."""
    outcome = yield
    report = outcome.get_result()

    if report.failed and report.when in ("setup", "call"):
        browser = item.funcargs.get("driver")
        if browser is not None:
            try:
                screenshot_path = save_screenshot(browser, item.nodeid)
                print(f"Failure screenshot saved to: {screenshot_path}")
            except (OSError, WebDriverException) as error:
                print(f"Could not save failure screenshot: {error}")
