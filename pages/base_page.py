from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utilities.read_config import ReadConfig


# Base page class with common Selenium actions and explicit waits
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.default_wait = ReadConfig.get_explicit_wait()
        self.wait = WebDriverWait(driver, self.default_wait)

    # Wait until element is clickable and click it
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    # Wait for input box, clear old text, and enter new text
    def type_text(self, locator, text, press_tab=False):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)
        if press_tab:
            element.send_keys(Keys.TAB)

    # Wait for element and return its text
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text.strip()

    # Wait for input element and return its value attribute
    def get_value(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.get_attribute("value") or ""

    # Check if element is visible on the page
    def is_visible(self, locator, timeout=30):
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    # Check if element is enabled for input
    def is_enabled(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_enabled()
        except (TimeoutException, NoSuchElementException):
            return False

    # Check if element is visible and clickable
    def is_clickable(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            return element.is_displayed() and element.is_enabled()
        except (TimeoutException, NoSuchElementException):
            return False
