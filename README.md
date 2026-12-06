# Rosel SauceDemo Automation Final Project

This repository contains a beginner-friendly Python and Selenium test automation project for the public SauceDemo shop. It uses pytest, simple Page Object Model classes, and readable assertions.

## Submission folders

- SOURCE_CODE/Rosel_Saucedemo_Automation_Project/ contains the Python project and browser tests.
- DOCUMENTATION/ contains the project and test execution notes.
- TEST_CASES/ describes the automated coverage.
- TEST_REPORTS/ is where the executed HTML report is submitted.
- SCREENSHOTS/ stores screenshots captured for failed tests.
- BUG_REPORTS/ contains a simple format for recording observed problems.
- PRESENTATION/ contains an oral defense outline.

## Setup

Install Python 3.8 or newer and Google Chrome. Open a terminal in the automation project folder:

    cd SOURCE_CODE/Rosel_Saucedemo_Automation_Project

Create and activate a virtual environment.

On macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate

On Windows PowerShell:

    py -m venv .venv
    .venv\Scripts\Activate.ps1

Install the packages:

    python -m pip install -r requirements.txt

Selenium Manager can find or download the matching ChromeDriver when needed.

## Run and collect tests

From SOURCE_CODE/Rosel_Saucedemo_Automation_Project, collect the test cases:

    pytest --collect-only

Run the suite and create its HTML report:

    pytest --html=reports/test_report.html --self-contained-html

The report is written inside the source project. Copy the finished report to TEST_REPORTS/ for submission. Failure screenshots are saved inside the source project's screenshots/ folder and can be copied to the root SCREENSHOTS/ folder.

## Test accounts

All six public SauceDemo sample accounts are defined in config/config.py. Every account uses secret_sauce. The tests check successful access for the five available accounts and the expected error for locked_out_user.

The suite uses parameterized tests, so each account, field, sort option, and product example is collected as its own pytest case. The current test files define 78 cases.

## Browser settings

Chrome runs headlessly by default. Change HEADLESS to False in config/config.py to watch the browser while debugging. The shared pytest fixture closes Chrome after each test and saves a uniquely named screenshot when setup or a test step fails.
