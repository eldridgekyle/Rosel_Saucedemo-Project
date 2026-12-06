# Project overview

This project checks common SauceDemo shopping tasks with Python, pytest, and Selenium.

## How the code is organized

- config/config.py holds the website address, sample accounts, password, and wait timeout.
- pages/ holds one small page class for login, inventory, cart, checkout, and order overview.
- tests/ holds step-by-step tests with pytest assertions.
- utilities/helpers.py saves screenshots with a test name and timestamp.
- conftest.py starts and closes Chrome and captures a screenshot when setup or a test fails.

The page classes use explicit waits so actions wait for visible or clickable page elements instead of pausing for a fixed time.

## Accounts

The tests use the six public sample accounts in config/config.py. The five accounts expected to enter the inventory page are tested with the shared sample password. The locked account and incorrect passwords are tested as negative cases.
