from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class DropdownPage(BasePage):
    """
    Page Object encapsulating the Select Dropdown List Demo page.
    """

    DROPDOWN_SELECT = (By.ID, "select-demo")
    SELECTED_VALUE_TEXT = (By.CSS_SELECTOR, ".selected-value")

    def __init__(self, driver):
        super().__init__(driver)

    def select_day(self, day_name: str):
        """Selects a day from the dropdown by visible text using Select class."""
        dropdown_elem = self.wait_for_element(self.DROPDOWN_SELECT)
        select = Select(dropdown_elem)
        select.select_by_visible_text(day_name)
        return self

    def get_selected_day(self) -> str:
        """Returns currently selected option visible text."""
        dropdown_elem = self.wait_for_element(self.DROPDOWN_SELECT)
        select = Select(dropdown_elem)
        return select.first_selected_option.text.strip()

    def get_display_text(self) -> str:
        """Returns message text displayed below dropdown."""
        return self.get_text(self.SELECTED_VALUE_TEXT)
