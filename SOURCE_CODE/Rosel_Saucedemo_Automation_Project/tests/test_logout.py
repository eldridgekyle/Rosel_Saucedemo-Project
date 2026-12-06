"""Tests for logging out and protecting signed-in pages."""

from config.config import BASE_URL, PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def log_in(driver):
    """Open SauceDemo and sign in with the standard account."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USER, PASSWORD)
    return login_page


def test_logout_link_is_visible_in_the_open_menu(driver):
    log_in(driver)
    inventory_page = InventoryPage(driver)
    inventory_page.open_menu()

    assert inventory_page.is_visible(InventoryPage.LOGOUT_LINK)


def test_user_can_log_out_to_the_login_page(driver):
    login_page = log_in(driver)
    inventory_page = InventoryPage(driver)
    inventory_page.open_menu()
    inventory_page.logout()

    assert login_page.is_login_form_visible()


def test_inventory_page_requires_login_after_logout(driver):
    login_page = log_in(driver)
    inventory_page = InventoryPage(driver)
    inventory_page.open_menu()
    inventory_page.logout()

    driver.get(f"{BASE_URL}inventory.html")

    assert login_page.is_login_form_visible()
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
