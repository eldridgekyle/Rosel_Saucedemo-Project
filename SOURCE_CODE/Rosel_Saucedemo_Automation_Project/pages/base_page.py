"""Common browser actions used by the page classes."""

from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait

from config.config import WAIT_TIMEOUT


class BasePage:
    """A small set of helpers for finding and using page elements."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    def open(self, url):
        """Open a web address in the browser."""
        self.driver.get(url)

    def find(self, locator):
        """Wait for one visible element and return it."""
        try:
            return self.wait.until(expected.visibility_of_element_located(locator))
        except (NoSuchElementException, TimeoutException) as error:
            raise AssertionError(f"Element was not visible: {locator}") from error

    def find_all(self, locator):
        """Wait for matching elements and return them."""
        try:
            return self.wait.until(expected.presence_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def click(self, locator):
        """Wait until an element can be clicked, then click it."""
        try:
            self.wait.until(expected.element_to_be_clickable(locator)).click()
        except (NoSuchElementException, TimeoutException) as error:
            raise AssertionError(f"Element was not clickable: {locator}") from error

    def type_text(self, locator, text):
        """Clear a text box and type the supplied text."""
        text_box = self.find(locator)
        text_box.clear()
        text_box.send_keys(text)

    def get_text(self, locator):
        """Return the visible text from an element."""
        return self.find(locator).text

    def is_visible(self, locator):
        """Return True when an element becomes visible before the timeout."""
        try:
            return self.wait.until(
                expected.visibility_of_element_located(locator)
            ).is_displayed()
        except (NoSuchElementException, TimeoutException):
            return False
