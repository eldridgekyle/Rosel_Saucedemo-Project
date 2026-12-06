"""Page actions for the shopping cart."""

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_names(self):
        """Return the names of products in the cart."""
        try:
            return [
                item.text for item in self.driver.find_elements(*self.CART_ITEM_NAMES)
            ]
        except NoSuchElementException:
            return []

    def get_item_count(self):
        """Return the cart badge count, or zero when there is no badge."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)

    def remove_item(self, product_id="sauce-labs-backpack"):
        """Remove a product using its SauceDemo product ID."""
        self.click((By.ID, f"remove-{product_id}"))

    def continue_shopping(self):
        """Return from the cart to the inventory page."""
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        """Continue to the checkout information form."""
        self.click(self.CHECKOUT_BUTTON)
