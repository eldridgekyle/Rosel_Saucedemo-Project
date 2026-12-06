"""Tests for adding products to and removing products from the cart."""

from config.config import PASSWORD, STANDARD_USERNAME
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_added_item_appears_in_cart_and_can_be_removed(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    assert cart_page.get_item_names() == ["Sauce Labs Backpack"]

    cart_page.remove_item()
    assert cart_page.get_item_names() == []
