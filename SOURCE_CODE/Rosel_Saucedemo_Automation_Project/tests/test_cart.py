"""Tests for cart contents and cart navigation."""

import pytest

from config.config import PASSWORD, STANDARD_USER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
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


def open_cart_with_item(driver, product_id):
    """Log in, add one product, and open the cart."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart(product_id)
    inventory_page.open_cart()
    return CartPage(driver)


def test_cart_is_empty_before_an_item_is_added(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.open_cart()
    cart_page = CartPage(driver)

    assert cart_page.get_item_names() == []
    assert cart_page.get_item_count() == 0


@pytest.mark.parametrize(("product_id", "product_name"), PRODUCTS)
def test_each_added_product_appears_in_cart(driver, product_id, product_name):
    cart_page = open_cart_with_item(driver, product_id)

    assert cart_page.get_item_names() == [product_name]
    assert cart_page.get_item_count() == 1


@pytest.mark.parametrize(("product_id", "product_name"), PRODUCTS)
def test_each_product_can_be_removed_from_cart(driver, product_id, product_name):
    cart_page = open_cart_with_item(driver, product_id)
    cart_page.remove_item(product_id)

    assert cart_page.get_item_names() == []
    assert cart_page.get_item_count() == 0


def test_cart_count_matches_two_added_products(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.add_item_to_cart("sauce-labs-bike-light")
    inventory_page.open_cart()
    cart_page = CartPage(driver)

    assert cart_page.get_item_count() == 2
    assert set(cart_page.get_item_names()) == {
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    }


def test_continue_shopping_returns_to_inventory(driver):
    cart_page = open_cart_with_item(driver, "sauce-labs-backpack")
    cart_page.continue_shopping()

    assert InventoryPage(driver).is_inventory_page_visible()


def test_checkout_button_opens_checkout_form(driver):
    cart_page = open_cart_with_item(driver, "sauce-labs-backpack")
    cart_page.checkout()

    assert CheckoutPage(driver).is_visible(CheckoutPage.FIRST_NAME_INPUT)
