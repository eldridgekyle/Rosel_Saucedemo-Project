"""Tests for successful and unsuccessful logins."""

from config.config import (
    LOCKED_OUT_USERNAME,
    PASSWORD,
    STANDARD_USERNAME,
    WRONG_PASSWORD,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_standard_user_can_log_in(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, PASSWORD)

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_inventory_page_visible()


def test_locked_out_user_sees_an_error(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(LOCKED_OUT_USERNAME, PASSWORD)

    assert "locked out" in login_page.get_error_message().lower()


def test_wrong_password_sees_an_error(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(STANDARD_USERNAME, WRONG_PASSWORD)

    assert "do not match" in login_page.get_error_message()
