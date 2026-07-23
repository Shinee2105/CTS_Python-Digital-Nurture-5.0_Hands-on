from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """
    BasePage encapsulates common WebDriver operations and explicit waits.
    All Page Objects inherit from BasePage.
    """

    def __init__(self, driver):
        self.driver = driver

    def navigate_to(self, url: str):
        """Navigates to the specified URL."""
        self.driver.get(url)

    def get_title(self) -> str:
        """Returns the current page title."""
        return self.driver.title

    def wait_for_element(self, locator: tuple, timeout: int = 10):
        """Waits for an element to be visible in the DOM and returns it."""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator: tuple, timeout: int = 10):
        """Waits for an element to be clickable and returns it."""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def send_keys(self, locator: tuple, text: str):
        """Waits for element and sends keystrokes."""
        elem = self.wait_for_element(locator)
        elem.clear()
        elem.send_keys(text)

    def click(self, locator: tuple):
        """Waits for element to be clickable and clicks it."""
        elem = self.wait_for_clickable(locator)
        elem.click()

    def get_text(self, locator: tuple) -> str:
        """Waits for element and returns its text content."""
        elem = self.wait_for_element(locator)
        return elem.text.strip()
