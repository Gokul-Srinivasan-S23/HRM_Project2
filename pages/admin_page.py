from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


# Page object for Admin User Management
class AdminPage(BasePage):
    ADMIN_MENU = (By.XPATH, "//span[text()='Admin']")
    ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")

    USER_ROLE_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[1]")
    ESS_ROLE_OPTION = (By.XPATH, "//div[@role='option']//span[text()='ESS']")

    STATUS_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[2]")
    ENABLED_STATUS_OPTION = (By.XPATH, "//div[@role='option']//span[text()='Enabled']")

    EMPLOYEE_NAME_INPUT = (By.XPATH, "//input[@placeholder='Type for hints...']")
    EMPLOYEE_OPTION = (By.XPATH, "//div[@role='listbox']//span[not(contains(., 'Searching'))]")

    USERNAME_INPUT = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")
    PASSWORD_INPUT = (By.XPATH, "(//input[@type='password'])[1]")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "(//input[@type='password'])[2]")
    SAVE_BUTTON = (By.XPATH, "//button[@type='submit']")
    SUCCESS_TOAST = (By.XPATH, "//p[contains(@class, 'oxd-text--toast-message')]")

    SEARCH_USERNAME_INPUT = (
        By.XPATH,
        "//label[text()='Username']/../following-sibling::div//input",
    )
    SEARCH_BUTTON = (By.XPATH, "//button[@type='submit']")

    def open_admin_menu(self):
        self.click(self.ADMIN_MENU)

    def click_add(self):
        self.click(self.ADD_BUTTON)

    def select_ess_role(self):
        self.click(self.USER_ROLE_DROPDOWN)
        self.click(self.ESS_ROLE_OPTION)

    def select_enabled_status(self):
        self.click(self.STATUS_DROPDOWN)
        self.click(self.ENABLED_STATUS_OPTION)

    def select_employee(self, hint_text):
        self.type_text(self.EMPLOYEE_NAME_INPUT, hint_text)
        # Wait for the 'Searching....' loading item to go away
        self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, "//div[contains(., 'Searching')]"))
        )
        self.click(self.EMPLOYEE_OPTION)

    def create_user(self, employee_hint, username, password):
        self.click_add()
        self.select_ess_role()
        self.select_employee(employee_hint)
        self.select_enabled_status()
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.type_text(self.CONFIRM_PASSWORD_INPUT, password)
        self.click(self.SAVE_BUTTON)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_TOAST)

    def search_user(self, username):
        self.type_text(self.SEARCH_USERNAME_INPUT, username)
        self.click(self.SEARCH_BUTTON)

    def is_user_present_in_table(self, username):
        user_cell = (By.XPATH, f"//div[@role='row']//div[text()='{username}']")
        return self.is_visible(user_cell)
