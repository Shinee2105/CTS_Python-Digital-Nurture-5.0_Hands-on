import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# Step 48: Session-scoped base_url fixture
@pytest.fixture(scope="session")
def base_url():
    return "https://www.lambdatest.com/selenium-playground/"


# Step 41: Function-scoped driver fixture with setup & teardown
@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver_instance = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver_instance.implicitly_wait(5)
    
    yield driver_instance

    # Teardown phase
    driver_instance.quit()


# Step 46: Pytest hook to capture screenshot on test failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver_instance = item.funcargs.get("driver")
        if driver_instance:
            test_name = item.name.replace("[", "_").replace("]", "_").replace("-", "_")
            screenshot_name = f"{test_name}_failure.png"
            try:
                driver_instance.save_screenshot(screenshot_name)
                print(f"\n[FAILURE SCREENSHOT] Saved screenshot: {screenshot_name}")
            except Exception as e:
                print(f"\n[FAILURE SCREENSHOT ERROR] Failed capturing screenshot: {e}")
