"""Tests for inventory controls, sorting, and shopping cart buttons."""

import pytest

from config.config import PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


PRODUCTS = [
    ("sauce-labs-backpack", "Sauce Labs Backpack"),
    ("sauce-labs-bike-light", "Sauce Labs Bike Light"),
    ("sauce-labs-bolt-t-shirt", "Sauce Labs Bolt T-Shirt"),
    ("sauce-labs-fleece-jacket", "Sauce Labs Fleece Jacket"),
    ("sauce-labs-onesie", "Sauce Labs Onesie"),
    ("test.allthethings()-t-shirt-(red)", "Test.allTheThings() T-Shirt (Red)"),
]


def open_inventory(driver):
    """Log in with the standard account and return the inventory page."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)
    return InventoryPage(driver)


@pytest.mark.parametrize(
    "locator",
    [
        InventoryPage.PAGE_TITLE,
        InventoryPage.SORT_MENU,
        InventoryPage.CART_LINK,
        InventoryPage.MENU_BUTTON,
    ],
    ids=["page-title", "sort-menu", "cart-link", "menu-button"],
)
def test_inventory_controls_are_visible(driver, locator):
    inventory_page = open_inventory(driver)

    assert inventory_page.is_visible(locator)


def test_inventory_shows_six_products(driver):
    inventory_page = open_inventory(driver)

    assert len(inventory_page.get_product_names()) == 6


@pytest.mark.parametrize(
    ("sort_option", "sort_by_name", "reverse"),
    [
        ("az", True, False),
        ("za", True, True),
        ("lohi", False, False),
        ("hilo", False, True),
    ],
    ids=["name-a-to-z", "name-z-to-a", "price-low-to-high", "price-high-to-low"],
)
def test_products_can_be_sorted(driver, sort_option, sort_by_name, reverse):
    inventory_page = open_inventory(driver)
    inventory_page.sort_products(sort_option)

    if sort_by_name:
        names = inventory_page.get_product_names()
        expected_names = sorted(names, key=str.lower, reverse=reverse)
        assert names == expected_names
    else:
        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices, reverse=reverse)


@pytest.mark.parametrize(("product_id", "product_name"), PRODUCTS)
def test_each_product_can_be_added_to_cart(driver, product_id, product_name):
    inventory_page = open_inventory(driver)
    inventory_page.add_item_to_cart(product_id)

    assert inventory_page.get_cart_item_count() == 1


@pytest.mark.parametrize(("product_id", "product_name"), PRODUCTS)
def test_each_product_can_be_removed_from_cart_on_inventory(driver, product_id, product_name):
    inventory_page = open_inventory(driver)
    inventory_page.add_item_to_cart(product_id)
    inventory_page.remove_item_from_cart(product_id)

    assert inventory_page.get_cart_item_count() == 0


def test_product_images_are_visible(driver):
    inventory_page = open_inventory(driver)

    assert inventory_page.all_product_images_are_visible()


def test_back_button_returns_from_cart_to_inventory(driver):
    inventory_page = open_inventory(driver)
    inventory_page.open_cart()
    driver.back()

    assert inventory_page.is_inventory_page_visible()


def test_refresh_keeps_inventory_page_open(driver):
    inventory_page = open_inventory(driver)
    driver.refresh()

    assert inventory_page.is_inventory_page_visible()
    assert len(inventory_page.get_product_names()) == 6
