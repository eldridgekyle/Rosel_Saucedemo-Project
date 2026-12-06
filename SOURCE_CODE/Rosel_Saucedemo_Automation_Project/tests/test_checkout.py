"""Tests for checkout form fields and required-field validation."""

import pytest

from config.config import (
    CHECKOUT_FIRST_NAME,
    CHECKOUT_LAST_NAME,
    CHECKOUT_POSTAL_CODE,
    PASSWORD,
    STANDARD_USER,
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
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart()
    inventory_page.open_cart()

    CartPage(driver).checkout()
    return CheckoutPage(driver)


def test_valid_checkout_information_opens_order_overview(driver):
    checkout_page = open_checkout_form(driver)
    checkout_page.fill_checkout_info(
        CHECKOUT_FIRST_NAME,
        CHECKOUT_LAST_NAME,
        CHECKOUT_POSTAL_CODE,
    )
    checkout_page.continue_to_overview()

    assert OverviewPage(driver).get_page_title() == "Checkout: Overview"


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_message"),
    [
        ("", CHECKOUT_LAST_NAME, CHECKOUT_POSTAL_CODE, "First Name is required"),
        (CHECKOUT_FIRST_NAME, "", CHECKOUT_POSTAL_CODE, "Last Name is required"),
        (CHECKOUT_FIRST_NAME, CHECKOUT_LAST_NAME, "", "Postal Code is required"),
    ],
    ids=["first-name-empty", "last-name-empty", "postal-code-empty"],
)
def test_each_required_checkout_field_is_validated(
    driver, first_name, last_name, postal_code, expected_message
):
    checkout_page = open_checkout_form(driver)
    checkout_page.fill_checkout_info(first_name, last_name, postal_code)
    checkout_page.continue_to_overview()

    assert expected_message in checkout_page.get_error_message()


def test_all_empty_checkout_fields_show_first_required_error(driver):
    checkout_page = open_checkout_form(driver)
    checkout_page.continue_to_overview()

    assert "First Name is required" in checkout_page.get_error_message()


def test_one_character_checkout_values_are_accepted(driver):
    checkout_page = open_checkout_form(driver)
    checkout_page.fill_checkout_info("A", "B", "1")
    checkout_page.continue_to_overview()

    assert OverviewPage(driver).get_page_title() == "Checkout: Overview"


@pytest.mark.parametrize(
    "locator",
    [
        CheckoutPage.FIRST_NAME_INPUT,
        CheckoutPage.LAST_NAME_INPUT,
        CheckoutPage.POSTAL_CODE_INPUT,
        CheckoutPage.CONTINUE_BUTTON,
    ],
    ids=["first-name", "last-name", "postal-code", "continue-button"],
)
def test_checkout_form_controls_are_visible(driver, locator):
    checkout_page = open_checkout_form(driver)

    assert checkout_page.is_visible(locator)
