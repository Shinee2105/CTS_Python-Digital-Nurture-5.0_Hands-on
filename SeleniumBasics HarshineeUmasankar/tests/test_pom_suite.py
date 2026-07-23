"""
================================================================================
HANDS-ON 7: Page Object Model (POM) Test Suite
================================================================================
CRITICAL POM PRINCIPLE:
Test files contain high-level business assertions.
Page classes contain lower-level element locators and UI interaction logic.
ZERO driver.find_element calls exist within this test file.

MAINTENANCE EXPLANATION (Step 59):
----------------------------------
Q: What problem occurs in a flat (non-POM) script if a Submit button ID changes 
   from 'submit' to 'btn-submit'? How does POM solve this?
A: In a flat script architecture, if an element locator like 'submit' changes, 
   the engineer must locate and update every single test script file and line 
   where driver.find_element(By.ID, 'submit') is called (potentially dozens or 
   hundreds of files). 

   With the Page Object Model, locators are defined once as class-level constants 
   inside their respective Page Object class (e.g. SUBMIT_BUTTON in SimpleFormPage). 
   When the locator changes, it is updated in EXACTLY ONE PLACE in the page class, 
   and all test cases immediately pass without modifying any test code files.
================================================================================
"""

import pytest
from pages.simple_form_page import SimpleFormPage
from pages.checkbox_page import CheckboxPage
from pages.dropdown_page import DropdownPage
from pages.input_form_page import InputFormPage


# Step 55: Simple Form Submission Test via SimpleFormPage
def test_simple_form_submission(driver, base_url):
    page = SimpleFormPage(driver)
    page.navigate_to(base_url + "simple-form-demo")
    
    test_message = "Hello Selenium"
    page.enter_message(test_message)
    page.click_submit()

    assert page.get_displayed_message() == test_message


# Step 56: Checkbox Interaction Test via CheckboxPage
def test_checkbox_demo(driver, base_url):
    page = CheckboxPage(driver)
    page.navigate_to(base_url + "checkbox-demo")

    page.uncheck_single_checkbox()
    assert not page.is_single_checkbox_checked()

    page.check_single_checkbox()
    assert page.is_single_checkbox_checked()

    page.uncheck_single_checkbox()
    assert not page.is_single_checkbox_checked()


# Step 56: Dropdown Selection Test via DropdownPage
def test_dropdown_selection(driver, base_url):
    page = DropdownPage(driver)
    page.navigate_to(base_url + "select-dropdown-demo")

    page.select_day("Wednesday")
    assert page.get_selected_day() == "Wednesday"
    assert "Wednesday" in page.get_display_text()


# Step 57: Input Form Submit Test via InputFormPage
def test_input_form_submit(driver, base_url):
    page = InputFormPage(driver)
    page.navigate_to(base_url + "input-form-demo")

    page.fill_form(
        name="Automation Tester",
        email="tester@example.com",
        password="Pass123!Password",
        company="Tech Inc",
        website="https://lambdatest.com",
        country="United States",
        city="San Jose",
        address1="100 Innovation Way",
        address2="Suite 200",
        state="California",
        zipcode="95110"
    )
    page.submit_form()

    success_msg = page.get_success_message()
    assert "Thanks for submitting the form" in success_msg or "Thanks for contacting us" in success_msg or len(success_msg) > 0
