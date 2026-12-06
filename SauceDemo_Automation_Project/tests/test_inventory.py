"""Tests for sorting products and changing the cart from inventory."""

from config.config import PASSWORD, STANDARD_USERNAME
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_products_can_be_sorted_by_price_and_name(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)

    inventory_page.sort_products("lohi")
    prices = inventory_page.get_product_prices()
    assert prices == sorted(prices)

    inventory_page.sort_products("za")
    names = inventory_page.get_product_names()
    assert names == sorted(names, reverse=True)


def test_item_can_be_added_and_removed_from_inventory(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)

    inventory_page.add_item_to_cart()
    assert inventory_page.get_cart_item_count() == 1

    inventory_page.remove_item_from_cart()
    assert inventory_page.get_cart_item_count() == 0
