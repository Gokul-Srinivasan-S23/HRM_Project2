from selenium.webdriver.common.by import By

from pages.base_page import BasePage


# Page object for the Forgot Password page
class ForgotPasswordPage(BasePage):
    USERNAME_INPUT = (By.NAME, "username")
    RESET_BUTTON = (By.XPATH, "//button[@type='submit']")
    # Matches reset confirmation or demo SMTP notice heading
    CONFIRMATION_HEADING = (By.XPATH, "//h6[contains(., 'Reset')]")

    def request_password_reset(self, username):
        self.type_text(self.USERNAME_INPUT, username)
        self.click(self.RESET_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(self.CONFIRMATION_HEADING)
