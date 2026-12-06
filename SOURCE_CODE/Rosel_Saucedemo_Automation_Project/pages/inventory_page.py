"""Page actions for the product inventory screen."""

from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_IMAGES = (By.CSS_SELECTOR, ".inventory_item_img img")
    SORT_MENU = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_inventory_page_visible(self):
        """Check that the inventory page title is visible."""
        return self.is_visible(self.PAGE_TITLE)

    def get_product_names(self):
        """Return the names of all products currently shown."""
        return [item.text for item in self.find_all(self.PRODUCT_NAMES)]

    def get_product_prices(self):
        """Return product prices as Decimal values for accurate comparisons."""
        price_texts = [
            item.text.replace("$", "") for item in self.find_all(self.PRODUCT_PRICES)
        ]
        return [Decimal(price) for price in price_texts]

    def sort_products(self, option):
        """Choose a sort option such as 'az' or 'lohi'."""
        Select(self.find(self.SORT_MENU)).select_by_value(option)

    def add_item_to_cart(self, product_id="sauce-labs-backpack"):
        """Add a product using its SauceDemo product ID."""
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def remove_item_from_cart(self, product_id="sauce-labs-backpack"):
        """Remove a product from the inventory page."""
        self.click((By.ID, f"remove-{product_id}"))

    def get_cart_item_count(self):
        """Return the number on the cart icon, or zero when the cart is empty."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)

    def all_product_images_are_visible(self):
        """Check that each product image is displayed."""
        images = self.find_all(self.PRODUCT_IMAGES)
        return len(images) == 6 and all(image.is_displayed() for image in images)

    def open_cart(self):
        """Open the shopping cart."""
        self.click(self.CART_LINK)

    def open_menu(self):
        """Open the side menu."""
        self.click(self.MENU_BUTTON)

    def logout(self):
        """Choose Log out from the open side menu."""
        self.click(self.LOGOUT_LINK)
