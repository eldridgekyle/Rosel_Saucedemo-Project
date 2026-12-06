"""Small helper functions used by the tests."""

from datetime import datetime
from pathlib import Path
import re


PROJECT_FOLDER = Path(__file__).resolve().parent.parent
SCREENSHOTS_FOLDER = PROJECT_FOLDER / "screenshots"


def save_screenshot(driver, test_name):
    """Save a uniquely named screenshot with the test name and current time."""
    SCREENSHOTS_FOLDER.mkdir(parents=True, exist_ok=True)

    safe_test_name = re.sub(r"[^A-Za-z0-9_-]", "_", test_name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    screenshot_path = SCREENSHOTS_FOLDER / f"{safe_test_name}_{timestamp}.png"

    driver.save_screenshot(str(screenshot_path))
    return screenshot_path
