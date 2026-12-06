"""Tests for order completion and checkout price calculations."""

from decimal import Decimal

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


ORDER_EXAMPLES = [
    (["sauce-labs-backpack"], Decimal("29.99"), Decimal("2.40"), Decimal("32.39")),
    (
        ["sauce-labs-backpack", "sauce-labs-bike-light"],
        Decimal("39.98"),
        Decimal("3.20"),
        Decimal("43.18"),
    ),
]


def open_order_overview(driver, product_ids):
    """Build an order and stop at the overview page."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    for product_id in product_ids:
        inventory_page.add_item_to_cart(product_id)
    inventory_page.open_cart()

    CartPage(driver).checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_info(
        CHECKOUT_FIRST_NAME,
        CHECKOUT_LAST_NAME,
        CHECKOUT_POSTAL_CODE,
    )
    checkout_page.continue_to_overview()
    return OverviewPage(driver)


def test_user_can_complete_an_order(driver):
    overview_page = open_order_overview(driver, ["sauce-labs-backpack"])
    overview_page.finish_order()

    assert overview_page.get_confirmation_message() == "Thank you for your order!"


@pytest.mark.parametrize(
    ("product_ids", "expected_subtotal", "expected_tax", "expected_total"),
    ORDER_EXAMPLES,
    ids=["one-item-subtotal", "two-item-subtotal"],
)
def test_item_subtotal_matches_product_prices(
    driver, product_ids, expected_subtotal, expected_tax, expected_total
):
    overview_page = open_order_overview(driver, product_ids)

    assert overview_page.get_subtotal() == expected_subtotal


@pytest.mark.parametrize(
    ("product_ids", "expected_subtotal", "expected_tax", "expected_total"),
    ORDER_EXAMPLES,
    ids=["one-item-tax", "two-item-tax"],
)
def test_tax_is_eight_percent_of_subtotal(
    driver, product_ids, expected_subtotal, expected_tax, expected_total
):
    overview_page = open_order_overview(driver, product_ids)
    calculated_tax = (overview_page.get_subtotal() * Decimal("0.08")).quantize(
        Decimal("0.01")
    )

    assert overview_page.get_tax() == expected_tax
    assert overview_page.get_tax() == calculated_tax


@pytest.mark.parametrize(
    ("product_ids", "expected_subtotal", "expected_tax", "expected_total"),
    ORDER_EXAMPLES,
    ids=["one-item-total", "two-item-total"],
)
def test_final_total_equals_subtotal_plus_tax(
    driver, product_ids, expected_subtotal, expected_tax, expected_total
):
    overview_page = open_order_overview(driver, product_ids)

    assert overview_page.get_total() == expected_subtotal + expected_tax
    assert overview_page.get_total() == expected_total


def test_cancel_checkout_returns_to_inventory(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart()
    inventory_page.open_cart()
    CartPage(driver).checkout()

    CheckoutPage(driver).cancel()

    assert InventoryPage(driver).is_inventory_page_visible()
