from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InputFormPage(BasePage):
    """
    Page Object encapsulating the Input Form Submit page.
    """

    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.CSS_SELECTOR, "#inputEmail4")
    PASSWORD_INPUT = (By.ID, "inputPassword4")
    COMPANY_INPUT = (By.ID, "company")
    WEBSITE_INPUT = (By.ID, "websitename")
    COUNTRY_SELECT = (By.NAME, "country")
    CITY_INPUT = (By.ID, "inputCity")
    ADDRESS1_INPUT = (By.ID, "inputAddress1")
    ADDRESS2_INPUT = (By.ID, "inputAddress2")
    STATE_INPUT = (By.ID, "inputState")
    ZIP_INPUT = (By.ID, "inputZip")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-msg")

    def __init__(self, driver):
        super().__init__(driver)

    def fill_form(
        self,
        name: str = "John Doe",
        email: str = "john.doe@example.com",
        password: str = "Secret123",
        company: str = "QA Corp",
        website: str = "https://example.com",
        country: str = "United States",
        city: str = "New York",
        address1: str = "123 Main St",
        address2: str = "Suite 400",
        state: str = "NY",
        zipcode: str = "10001"
    ):
        """Fills out all fields on the Input Form Submit page."""
        self.send_keys(self.NAME_INPUT, name)
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.send_keys(self.COMPANY_INPUT, company)
        self.send_keys(self.WEBSITE_INPUT, website)
        
        country_elem = self.wait_for_element(self.COUNTRY_SELECT)
        Select(country_elem).select_by_visible_text(country)

        self.send_keys(self.CITY_INPUT, city)
        self.send_keys(self.ADDRESS1_INPUT, address1)
        self.send_keys(self.ADDRESS2_INPUT, address2)
        self.send_keys(self.STATE_INPUT, state)
        self.send_keys(self.ZIP_INPUT, zipcode)
        return self

    def submit_form(self):
        """Clicks the Submit button."""
        self.click(self.SUBMIT_BUTTON)
        return self

    def get_success_message(self) -> str:
        """Returns success message text after form submission."""
        return self.get_text(self.SUCCESS_MESSAGE)
