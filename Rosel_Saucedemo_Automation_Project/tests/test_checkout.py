"""Tests for checkout information validation."""

from config.config import (
    CHECKOUT_FIRST_NAME,
    CHECKOUT_LAST_NAME,
    CHECKOUT_POSTAL_CODE,
    PASSWORD,
    STANDARD_USERNAME,
)
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage


def open_checkout_form(driver):
    """Log in, add one product, and open the checkout form."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.checkout()
    return CheckoutPage(driver)


def test_valid_checkout_information_opens_order_overview(driver):
    checkout_page = open_checkout_form(driver)
    checkout_page.fill_checkout_info(
        CHECKOUT_FIRST_NAME,
        CHECKOUT_LAST_NAME,
        CHECKOUT_POSTAL_CODE,
    )
    checkout_page.continue_to_overview()

    overview_page = OverviewPage(driver)
    assert overview_page.get_page_title() == "Checkout: Overview"


def test_missing_checkout_information_shows_an_error(driver):
    checkout_page = open_checkout_form(driver)
    checkout_page.continue_to_overview()

    assert "First Name is required" in checkout_page.get_error_message()
