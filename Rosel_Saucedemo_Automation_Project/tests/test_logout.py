"""Test that a signed-in user can log out from the side menu."""

from config.config import PASSWORD, STANDARD_USERNAME
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_user_can_log_out(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)

    inventory_page = InventoryPage(driver)
    inventory_page.open_menu()
    inventory_page.logout()

    assert login_page.is_login_form_visible()
