# Rosel SauceDemo Automation Project

This folder contains the Python automation source code for the repository's final project. It uses pytest and Selenium with simple page classes that keep browser actions separate from test steps.

## Install and run

From the repository root, enter this folder:

    cd SOURCE_CODE/Rosel_Saucedemo_Automation_Project

Create a virtual environment, activate it, and install the requirements:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

On Windows PowerShell, use py -m venv .venv and .venv\Scripts\Activate.ps1 instead of the first two commands.

Collect the test cases:

    pytest --collect-only

Run all tests and create the HTML report:

    pytest --html=reports/test_report.html --self-contained-html

The pytest.ini file is beside the tests, so its tests/ and reports/ paths are relative to this project folder. The root README.md explains the submission folders.

## Accounts and screenshots

The sample username and password settings are in config/config.py. Chrome starts in headless mode by default. When a test fails, conftest.py saves a timestamped screenshot in screenshots/.
