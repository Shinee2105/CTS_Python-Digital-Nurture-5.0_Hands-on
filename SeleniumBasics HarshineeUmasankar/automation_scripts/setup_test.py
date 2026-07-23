"""
================================================================================
HANDS-ON 4 - TASK 1: Selenium Architecture and Environment Setup
================================================================================

SELENIUM COMPONENT ARCHITECTURE:
--------------------------------
1. WebDriver:
   - A browser automation framework that provides a language-neutral wire protocol 
     (W3C WebDriver Standard) to control browsers natively. It communicates with 
     browser drivers (e.g., ChromeDriver, GeckoDriver) via HTTP REST APIs (JSON Wire 
     Protocol / W3C WebDriver Standard) to execute actions directly on the browser engine.

2. Selenium Grid:
   - A server hub and node architecture designed for parallel and distributed test 
     execution. It allows running tests concurrently across different operating systems, 
     browsers, and browser versions to drastically reduce execution time for large suites.

3. Selenium IDE:
   - A Chrome/Firefox browser extension used for rapid prototyping, record-and-playback 
     test scenario capture, and quick code generation into supported languages (Python, Java, etc.).

WHY GLOBAL IMPLICIT WAIT IS CONSIDERED A BAD PRACTICE:
------------------------------------------------------
- Implicit wait (`driver.implicitly_wait(10)`) forces WebDriver to poll the DOM globally 
  for EVERY element lookup when not immediately present.
- Mixing implicit waits with explicit waits (`WebDriverWait`) leads to unpredictable wait 
  times and non-deterministic test failures (e.g., wait times multiplying or timing out early).
- Explicit waits target specific element states (clickable, visible, presence) dynamically 
  without slowing down searches for non-existent or conditional elements.
================================================================================
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


def run_setup_test():
    print("[INFO] Setting up Chrome Options...")
    options = Options()
    # Step 27: Modify script to run in headless mode
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    print("[INFO] Initializing Chrome Driver using webdriver-manager...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    # Step 26: Add implicit wait (demonstration purpose)
    driver.implicitly_wait(10)

    try:
        url = "https://www.lambdatest.com/selenium-playground/"
        print(f"[INFO] Navigating to: {url}")
        driver.get(url)

        page_title = driver.title
        print(f"[SUCCESS] Page Title Retrieved: '{page_title}'")
        assert "Selenium Grid Online" in page_title or "LambdaTest" in page_title, "Page title validation failed!"
        print("[SUCCESS] Headless execution & title verification complete.")

    finally:
        print("[INFO] Closing the browser...")
        driver.quit()


if __name__ == "__main__":
    run_setup_test()
