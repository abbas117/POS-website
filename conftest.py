import pytest
from selenium import webdriver
import os
from datetime import datetime

@pytest.fixture(scope="class")
def setup(request):
    driver = webdriver.Chrome()
    driver.get("https://predev-order.aiposapp.com/menu")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()


#  PYTEST HOOK – SCREENSHOT ON FAILURE
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.instance.driver

        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        test_name = item.name
        file_path = f"{screenshots_dir}/{test_name}_{timestamp}.png"

        driver.save_screenshot(file_path)
        print(f"\n📸 Screenshot saved at: {file_path}")
