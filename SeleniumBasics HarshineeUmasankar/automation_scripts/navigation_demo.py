"""
================================================================================
HANDS-ON 4 - TASK 2: WebDriver Navigation and Window Commands
================================================================================
Demonstrates:
- Navigating to pages & checking URLs
- Browser back navigation
- Handling multiple windows/tabs via driver.window_handles
- Capturing screenshots
- Managing window dimensions
================================================================================
"""

import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def run_navigation_demo():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)

    try:
        # Step 28: Open Selenium Playground & Navigate to Simple Form Demo
        base_url = "https://www.lambdatest.com/selenium-playground/"
        print(f"[INFO] Navigating to target site: {base_url}")
        driver.get(base_url)

        # Click the 'Simple Form Demo' link
        simple_form_link = driver.find_element(By.LINK_TEXT, "Simple Form Demo")
        simple_form_link.click()

        # Assert URL contains 'simple-form-demo'
        current_url = driver.current_url
        print(f"[INFO] Current URL after click: {current_url}")
        assert "simple-form-demo" in current_url, f"Expected 'simple-form-demo' in URL, got {current_url}"
        print("[SUCCESS] URL assertion passed!")

        # Navigate back
        print("[INFO] Executing driver.back()...")
        driver.back()
        print(f"[INFO] URL after navigating back: {driver.current_url}")

        # Step 29: Open a new browser tab via execute_script
        print("[INFO] Opening new browser tab with Google...")
        driver.execute_script('window.open("https://www.google.com");')
        
        handles = driver.window_handles
        print(f"[INFO] Total open window handles: {len(handles)}")
        assert len(handles) >= 2, "Expected at least 2 open tabs!"

        # Switch to the new tab (index 1)
        driver.switch_to.window(handles[1])
        google_title = driver.title
        print(f"[SUCCESS] Switched to new tab. Google Tab Title: '{google_title}'")

        # Step 30: Switch back to original tab (index 0) and take screenshot
        driver.switch_to.window(handles[0])
        screenshot_path = "playground_screenshot.png"
        driver.save_screenshot(screenshot_path)
        assert os.path.exists(screenshot_path), "Screenshot file was not saved!"
        print(f"[SUCCESS] Switched back to original tab and saved screenshot to '{screenshot_path}'.")

        # Step 31: Demonstrate get_window_size() and set_window_size()
        initial_size = driver.get_window_size()
        print(f"[INFO] Initial Window Size: {initial_size}")

        driver.set_window_size(1280, 800)
        updated_size = driver.get_window_size()
        print(f"[SUCCESS] Updated Window Size to 1280x800: {updated_size}")

        """
        WHY CONSISTENT WINDOW SIZE MATTERS FOR RESPONSIVE UI AUTOMATION:
        --------------------------------------------------------------
        Modern web applications use responsive CSS breakpoints. Varying window dimensions
        can trigger mobile/tablet layouts where UI elements (e.g. navigation menus, buttons)
        collapse into hamburger menus or hide completely. Standardizing window size across test
        runs ensures consistent element locatability and prevents flaky layout-driven failures.
        """

    finally:
        driver.quit()


if __name__ == "__main__":
    run_navigation_demo()
