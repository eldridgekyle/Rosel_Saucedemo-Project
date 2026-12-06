# SauceDemo Automation Project

A beginner-friendly browser testing project for [SauceDemo](https://www.saucedemo.com/). It uses Python, pytest, Selenium, and a small Page Object Model so that page actions and tests are easy to follow.

## What you need

- Python 3.8 or newer
- Google Chrome installed
- An internet connection the first time Selenium Manager needs to find a matching ChromeDriver

## Install

Open a terminal in the Rosel_Saucedemo_Automation_Project folder, then create and activate a virtual environment.

On macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate

On Windows PowerShell:

    py -m venv .venv
    .venv\Scripts\Activate.ps1

Install the Python packages:

    python -m pip install -r requirements.txt

Selenium Manager is included with Selenium and can find or download a matching ChromeDriver when needed.

## Run the tests

Run all tests from this folder:

    pytest

The browser runs in headless mode by default. To watch the browser while debugging, change HEADLESS to False in config/config.py.

Pytest writes an HTML report to reports/test_report.html. If a test fails, the browser screenshot is saved in screenshots/ with the test name and a timestamp.

## Test accounts

The settings in config/config.py use the public SauceDemo sample accounts:

- standard_user with password secret_sauce for successful tests
- locked_out_user with password secret_sauce for the locked account test
- standard_user with an incorrect password for the wrong password test

## Project folders

- config/ stores the website address, test account names, and wait settings.
- pages/ contains small classes with locators and actions for each page.
- tests/ contains the pytest checks.
- utilities/ contains the screenshot helper.
- reports/ stores the HTML test report.
- screenshots/ stores screenshots from failed tests.
