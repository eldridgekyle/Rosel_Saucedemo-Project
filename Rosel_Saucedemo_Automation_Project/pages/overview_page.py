"""Page actions for reviewing and completing an order."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION_MESSAGE = (By.CLASS_NAME, "complete-header")

    def get_page_title(self):
        """Return the title shown on the checkout overview page."""
        return self.get_text(self.PAGE_TITLE)

    def finish_order(self):
        """Place the order from the overview page."""
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):
        """Return the thank-you message shown after placing an order."""
        return self.get_text(self.CONFIRMATION_MESSAGE)
