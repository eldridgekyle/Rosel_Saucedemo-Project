"""Page actions for reviewing and completing an order."""

from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION_MESSAGE = (By.CLASS_NAME, "complete-header")

    def get_page_title(self):
        """Return the title shown on the checkout overview page."""
        return self.get_text(self.PAGE_TITLE)

    def _get_amount(self, locator):
        """Read the dollar amount at the end of a summary label."""
        label_text = self.get_text(locator)
        return Decimal(label_text.split("$")[-1])

    def get_subtotal(self):
        """Return the order item subtotal."""
        return self._get_amount(self.SUBTOTAL_LABEL)

    def get_tax(self):
        """Return the tax shown for the order."""
        return self._get_amount(self.TAX_LABEL)

    def get_total(self):
        """Return the final order total."""
        return self._get_amount(self.TOTAL_LABEL)

    def finish_order(self):
        """Place the order from the overview page."""
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):
        """Return the thank-you message shown after placing an order."""
        return self.get_text(self.CONFIRMATION_MESSAGE)
