# Test execution notes

Run commands from SOURCE_CODE/Rosel_Saucedemo_Automation_Project.

    python -m pip install -r requirements.txt
    pytest --collect-only
    pytest --html=reports/test_report.html --self-contained-html

The parameterized cases are counted separately by pytest. The suite covers login accounts and validation, inventory controls and sorting, cart add/remove behavior, checkout validation, order price calculations, browser back and refresh actions, and page access after logout.

A failing test saves a timestamped PNG under the source project's screenshots/ folder. Copy those PNG files into the repository's root SCREENSHOTS/ folder when assembling the submission. Copy reports/test_report.html into the repository's root TEST_REPORTS/ folder after running the suite.
