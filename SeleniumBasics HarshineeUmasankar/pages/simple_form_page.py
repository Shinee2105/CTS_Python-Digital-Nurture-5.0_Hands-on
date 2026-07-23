from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SimpleFormPage(BasePage):
    """
    Page Object encapsulating the Simple Form Demo page.
    """

    # Class-level tuple locators
    MESSAGE_INPUT = (By.ID, "user-message")
    SUBMIT_BUTTON = (By.ID, "showInput")
    DISPLAYED_MESSAGE = (By.ID, "message")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_message(self, text: str):
        """Enters text into the user message input field."""
        self.send_keys(self.MESSAGE_INPUT, text)
        return self

    def click_submit(self):
        """Clicks the submit button ('Get Checked Value')."""
        self.click(self.SUBMIT_BUTTON)
        return self

    def get_displayed_message(self) -> str:
        """Returns the text displayed under 'Your Message:' section."""
        return self.get_text(self.DISPLAYED_MESSAGE)
