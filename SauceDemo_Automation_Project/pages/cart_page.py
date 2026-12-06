"""Page actions for the shopping cart."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_names(self):
        """Return the names of products in the cart."""
        return [item.text for item in self.driver.find_elements(*self.CART_ITEM_NAMES)]

    def remove_item(self, product_id="sauce-labs-backpack"):
        """Remove a product from the cart using its SauceDemo product ID."""
        self.click((By.ID, f"remove-{product_id}"))

    def continue_shopping(self):
        """Return from the cart to the inventory page."""
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        """Continue to the checkout information form."""
        self.click(self.CHECKOUT_BUTTON)
