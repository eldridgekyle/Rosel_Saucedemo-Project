"""A full test that places an order from login through confirmation."""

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


def test_user_can_complete_an_order(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_info(
        CHECKOUT_FIRST_NAME,
        CHECKOUT_LAST_NAME,
        CHECKOUT_POSTAL_CODE,
    )
    checkout_page.continue_to_overview()

    overview_page = OverviewPage(driver)
    overview_page.finish_order()

    assert overview_page.get_confirmation_message() == "Thank you for your order!"
