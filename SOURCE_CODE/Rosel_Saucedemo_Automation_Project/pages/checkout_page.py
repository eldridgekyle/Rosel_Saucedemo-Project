"""Page actions for the checkout information form."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def fill_checkout_info(self, first_name, last_name, postal_code):
        """Fill in the three required checkout fields."""
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def continue_to_overview(self):
        """Submit the checkout form and continue to the overview."""
        self.click(self.CONTINUE_BUTTON)

    def cancel(self):
        """Leave the checkout form and return to inventory."""
        self.click(self.CANCEL_BUTTON)

    def get_error_message(self):
        """Return the form error shown when checkout information is missing."""
        return self.get_text(self.ERROR_MESSAGE)
