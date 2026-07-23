"""
================================================================================
HANDS-ON 5: Locators — ID, Name, XPath, CSS Selectors & Explicit Waits
================================================================================
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager


"""
RANKING OF 6 LOCATOR STRATEGIES (From Most to Least Preferred):
--------------------------------------------------------------
1. By.ID: Most preferred. Fast, unique, least prone to UI structure changes, clean readability.
2. By.CSS_SELECTOR: High speed, highly flexible for complex parent/child/attribute selections.
3. By.NAME: Highly preferred for form field elements where 'name' attributes are standard.
4. By.CLASS_NAME: Good for styling-based targets, but can match multiple elements if classes are shared.
5. By.XPATH (Relative): Extremely powerful (supports text matching and axes), but slightly slower.
6. By.XPATH (Absolute): LEAST PREFERRED. Very fragile; breaks whenever HTML structure or layout changes.
"""


def test_locator_strategies(driver):
    print("\n--- TASK 1: LOCATOR STRATEGIES ---")
    driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

    # 1. By.ID
    elem_id = driver.find_element(By.ID, "user-message")
    assert elem_id is not None, "Failed locating by ID"

    # 2. By.CLASS_NAME
    elem_class = driver.find_element(By.CLASS_NAME, "form-control")
    assert elem_class is not None, "Failed locating by CLASS_NAME"

    # 3. By.TAG_NAME
    elem_tag = driver.find_element(By.TAG_NAME, "input")
    assert elem_tag is not None, "Failed locating by TAG_NAME"

    # 4. By.XPATH (Relative path with attribute)
    elem_xpath_rel = driver.find_element(By.XPATH, "//input[@id='user-message']")
    assert elem_xpath_rel is not None, "Failed locating by Relative XPath"

    # 5. By.XPATH (Absolute path sample)
    elem_xpath_abs = driver.find_element(By.XPATH, "//form[@id='get-input']//input[@id='user-message']")
    assert elem_xpath_abs is not None, "Failed locating by Absolute/Deep XPath"

    # Step 33: 3 Different CSS Selectors
    css_by_id = driver.find_element(By.CSS_SELECTOR, "#user-message")
    css_by_attr = driver.find_element(By.CSS_SELECTOR, "[placeholder='Please enter your Message']")
    css_by_child = driver.find_element(By.CSS_SELECTOR, "form#get-input div > input")
    assert css_by_id and css_by_attr and css_by_child, "CSS Selector strategies failed!"

    print("[SUCCESS] All input locator strategies verified on Simple Form Demo.")

    # Step 34: Checkbox Demo - XPath text() & contains()
    driver.get("https://www.lambdatest.com/selenium-playground/checkbox-demo")
    
    # Locate using text()
    cb_text = driver.find_element(By.XPATH, "//label[text()='Option 1']")
    assert cb_text is not None, "Failed locating label using text()"

    # Locate using contains()
    cb_contains = driver.find_elements(By.XPATH, "//label[contains(text(),'Option')]")
    assert len(cb_contains) >= 1, "Failed locating labels using contains(text())"
    print(f"[SUCCESS] Found {len(cb_contains)} option labels using XPath contains().")


def test_waits_and_expected_conditions(driver):
    print("\n--- TASK 2: WEBDRIVERWAIT & EXPECTED CONDITIONS ---")
    driver.get("https://www.lambdatest.com/selenium-playground/bootstrap-alert-messages-demo")

    wait = WebDriverWait(driver, 10)

    # Step 36: Explicit wait for Success alert
    success_btn = driver.find_element(By.ID, "normalbtn-success")
    success_btn.click()

    alert_elem = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-autocloseable-success"))
    )
    assert "Autoclosable success message" in alert_elem.text, "Alert text verification failed!"
    print(f"[SUCCESS] Explicit wait alert text matched: '{alert_elem.text.strip()}'")

    # Step 37: Performance comparison between time.sleep vs explicit wait
    # Timing with Explicit Wait
    start_explicit = time.time()
    normal_success_btn = wait.until(EC.element_to_be_clickable((By.ID, "normalbtn-success")))
    normal_success_btn.click()
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-autocloseable-success")))
    explicit_duration = time.time() - start_explicit

    # Timing with Hardcoded Sleep
    start_sleep = time.time()
    driver.find_element(By.ID, "normalbtn-success").click()
    time.sleep(3)  # Hardcoded static delay
    sleep_duration = time.time() - start_sleep

    print(f"[TIMING] Explicit Wait duration: {explicit_duration:.3f} seconds")
    print(f"[TIMING] Hardcoded sleep(3) duration: {sleep_duration:.3f} seconds")

    # Step 38: element_to_be_clickable explanation
    """
    DIFFERENCE BETWEEN visibility_of_element_located AND element_to_be_clickable:
    -----------------------------------------------------------------------------
    - visibility_of_element_located: Checks that the element is present in the DOM 
      AND has height/width > 0 (is rendered on screen).
    - element_to_be_clickable: Checks that the element is visible AND enabled (not disabled)
      AND not overlapped/obscured by any overlay or loader animation.
    """

    # Step 39: Demonstration of Custom FluentWait pattern (polling every 500ms ignoring NoSuchElementException)
    fluent_wait = WebDriverWait(
        driver, 
        timeout=10, 
        poll_frequency=0.5, 
        ignored_exceptions=[NoSuchElementException]
    )
    btn = fluent_wait.until(
        EC.element_to_be_clickable((By.ID, "normalbtn-success"))
    )
    assert btn is not None, "Fluent wait failed to return clickable button element"
    print("[SUCCESS] Custom FluentWait poll cycle executed successfully.")


def run_all_tests():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    try:
        test_locator_strategies(driver)
        test_waits_and_expected_conditions(driver)
    finally:
        driver.quit()


if __name__ == "__main__":
    run_all_tests()
