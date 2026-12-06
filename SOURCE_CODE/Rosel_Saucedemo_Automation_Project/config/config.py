"""Simple settings and test accounts for SauceDemo."""

BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"
WAIT_TIMEOUT = 20
HEADLESS = True

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PERFORMANCE_GLITCH_USER = "performance_glitch_user"
ERROR_USER = "error_user"
VISUAL_USER = "visual_user"

# The five accounts that should be able to enter the inventory page.
SUCCESSFUL_LOGIN_USERS = (
    STANDARD_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER,
)

CHECKOUT_FIRST_NAME = "Alex"
CHECKOUT_LAST_NAME = "Student"
CHECKOUT_POSTAL_CODE = "10001"
