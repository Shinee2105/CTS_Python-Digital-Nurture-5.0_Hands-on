import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


# Step 42 & Step 45: Parameterised form submission test
@pytest.mark.parametrize("message", ["Hello", "Selenium Automation", "12345"])
def test_simple_form_submission(driver, base_url, message):
    target_url = f"{base_url}simple-form-demo"
    driver.get(target_url)

    # Locate input field and enter text
    user_input = driver.find_element(By.ID, "user-message")
    user_input.clear()
    user_input.send_keys(message)

    # Click Submit button
    get_checked_value_btn = driver.find_element(By.ID, "showInput")
    get_checked_value_btn.click()

    # Wait for message display element
    display_elem = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    # Assert displayed message matches input
    assert display_elem.text == message, f"Expected '{message}', but got '{display_elem.text}'"


# Step 43: Checkbox interaction test
def test_checkbox_demo(driver, base_url):
    target_url = f"{base_url}checkbox-demo"
    driver.get(target_url)

    # Locate single checkbox
    single_cb = driver.find_element(By.ID, "isAgeSelected")

    # Verify initially not selected (or click to toggle)
    if single_cb.is_selected():
        single_cb.click()
    assert not single_cb.is_selected(), "Checkbox should initially be unselected!"

    # Click to check
    single_cb.click()
    assert single_cb.is_selected(), "Checkbox should be selected after click!"

    # Click to uncheck
    single_cb.click()
    assert not single_cb.is_selected(), "Checkbox should be deselected after second click!"


# Step 49: Dropdown selection test using Select class
def test_dropdown_selection(driver, base_url):
    target_url = f"{base_url}select-dropdown-demo"
    driver.get(target_url)

    # Locate select dropdown
    select_element = driver.find_element(By.ID, "select-demo")
    dropdown = Select(select_element)

    # Choose 'Wednesday'
    dropdown.select_by_value("Wednesday")

    # Assert selected option text is 'Wednesday'
    selected_option = dropdown.first_selected_option
    assert selected_option.text == "Wednesday", f"Expected 'Wednesday', but got '{selected_option.text}'"

    # Verify feedback message on page
    selected_text_elem = driver.find_element(By.CSS_SELECTOR, ".selected-value")
    assert "Wednesday" in selected_text_elem.text, "Selected text element did not display 'Wednesday'!"
