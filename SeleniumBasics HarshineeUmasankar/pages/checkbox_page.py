from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckboxPage(BasePage):
    """
    Page Object encapsulating the Checkbox Demo page.
    """

    SINGLE_CHECKBOX = (By.ID, "isAgeSelected")
    OPTION_CHECKBOXES = (By.XPATH, "//input[contains(@class, 'cb1-element')]")

    def __init__(self, driver):
        super().__init__(driver)

    def check_single_checkbox(self):
        """Checks the main single checkbox if not checked."""
        elem = self.wait_for_clickable(self.SINGLE_CHECKBOX)
        if not elem.is_selected():
            elem.click()
        return self

    def uncheck_single_checkbox(self):
        """Unchecks the main single checkbox if checked."""
        elem = self.wait_for_clickable(self.SINGLE_CHECKBOX)
        if elem.is_selected():
            elem.click()
        return self

    def is_single_checkbox_checked(self) -> bool:
        """Returns boolean state of single checkbox."""
        elem = self.wait_for_element(self.SINGLE_CHECKBOX)
        return elem.is_selected()

    def check_option(self, index: int = 0):
        """Checks an option checkbox by index (0-indexed)."""
        options = self.driver.find_elements(*self.OPTION_CHECKBOXES)
        if index < len(options):
            if not options[index].is_selected():
                options[index].click()
        return self

    def uncheck_option(self, index: int = 0):
        """Unchecks an option checkbox by index (0-indexed)."""
        options = self.driver.find_elements(*self.OPTION_CHECKBOXES)
        if index < len(options):
            if options[index].is_selected():
                options[index].click()
        return self

    def is_option_checked(self, index: int = 0) -> bool:
        """Returns boolean state of option checkbox by index."""
        options = self.driver.find_elements(*self.OPTION_CHECKBOXES)
        if index < len(options):
            return options[index].is_selected()
        return False
