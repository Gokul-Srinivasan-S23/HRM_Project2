from selenium.webdriver.common.by import By

from pages.base_page import BasePage


# Page object for the Login page
class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ERROR_ALERT = (By.XPATH, "//p[contains(@class, 'oxd-alert-content-text')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//p[contains(., 'Forgot your password?')]")

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        if self.is_visible(self.ERROR_ALERT, timeout=10):
            return self.get_text(self.ERROR_ALERT)
        return ""

    def is_username_ready(self):
        return self.is_visible(self.USERNAME_INPUT) and self.is_enabled(self.USERNAME_INPUT)

    def is_password_ready(self):
        return self.is_visible(self.PASSWORD_INPUT) and self.is_enabled(self.PASSWORD_INPUT)

    def is_login_button_visible(self):
        return self.is_visible(self.LOGIN_BUTTON)

    def click_forgot_password(self):
        self.click(self.FORGOT_PASSWORD_LINK)
