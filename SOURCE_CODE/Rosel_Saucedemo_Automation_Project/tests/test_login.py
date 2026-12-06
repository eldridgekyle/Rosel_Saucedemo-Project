"""Tests for successful and unsuccessful SauceDemo logins."""

import pytest

from config.config import (
    LOCKED_OUT_USER,
    PASSWORD,
    SUCCESSFUL_LOGIN_USERS,
    STANDARD_USER,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.parametrize("username", SUCCESSFUL_LOGIN_USERS)
def test_each_available_account_can_log_in(driver, username):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(username, PASSWORD)

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_inventory_page_visible()


def test_locked_out_account_is_refused(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(LOCKED_OUT_USER, PASSWORD)

    assert "locked out" in login_page.get_error_message().lower()


@pytest.mark.parametrize("username", SUCCESSFUL_LOGIN_USERS)
def test_wrong_password_is_refused_for_each_available_account(driver, username):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(username, "incorrect_password")

    assert "do not match" in login_page.get_error_message()


@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("", "", "Username is required"),
        ("", PASSWORD, "Username is required"),
        (STANDARD_USER, "", "Password is required"),
    ],
    ids=["both-empty", "username-empty", "password-empty"],
)
def test_empty_login_fields_show_a_helpful_error(
    driver, username, password, expected_message
):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(username, password)

    assert expected_message in login_page.get_error_message()


@pytest.mark.parametrize(
    "locator",
    [
        LoginPage.USERNAME_INPUT,
        LoginPage.PASSWORD_INPUT,
        LoginPage.LOGIN_BUTTON,
    ],
    ids=["username-field", "password-field", "login-button"],
)
def test_login_form_elements_are_visible(driver, locator):
    login_page = LoginPage(driver)
    login_page.open_login_page()

    assert login_page.is_visible(locator)
