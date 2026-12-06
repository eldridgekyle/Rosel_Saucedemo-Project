"""Common browser actions used by the page classes."""

from selenium.common.exceptions import TimeoutException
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
        """Wait for one element to appear, then return it."""
        return self.wait.until(expected.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Wait for matching elements to appear, then return them."""
        self.wait.until(expected.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Wait until an element can be clicked, then click it."""
        self.wait.until(expected.element_to_be_clickable(locator)).click()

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
        except TimeoutException:
            return False
