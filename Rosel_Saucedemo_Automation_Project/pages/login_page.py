"""Page actions for the SauceDemo login screen."""

from selenium.webdriver.common.by import By

from config.config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def open_login_page(self):
        """Open the SauceDemo login page."""
        self.open(BASE_URL)

    def login(self, username, password):
        """Enter a username and password, then submit the login form."""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        """Return the login error shown by the website."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_form_visible(self):
        """Check that the login button is visible on the page."""
        return self.is_visible(self.LOGIN_BUTTON)
