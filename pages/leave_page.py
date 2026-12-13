import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


# Page object for Leave (Assign Leave and Leave List)
class LeavePage(BasePage):
    LEAVE_MENU = (By.XPATH, "//span[text()='Leave']")
    ASSIGN_LEAVE_TAB = (By.XPATH, "//a[text()='Assign Leave']")
    LEAVE_LIST_TAB = (By.XPATH, "//a[text()='Leave List']")
    LEAVE_LIST_HEADING = (By.XPATH, "//h5[text()='Leave List']")

    EMPLOYEE_INPUT = (By.XPATH, "(//input[@placeholder='Type for hints...'])[1]")
    EMPLOYEE_OPTION = (By.XPATH, "//div[@role='listbox']//span[not(contains(., 'Searching'))]")

    LEAVE_TYPE_DROPDOWN = (
        By.XPATH,
        "//label[text()='Leave Type']/../following-sibling::div//div[@class='oxd-select-text-input']",
    )
    VACATION_LEAVE_OPTION = (By.XPATH, "//div[@role='option'][contains(., 'Vacation')]")

    FROM_DATE_INPUT = (By.XPATH, "(//input[@placeholder='yyyy-dd-mm'])[1]")
    TO_DATE_INPUT = (By.XPATH, "(//input[@placeholder='yyyy-dd-mm'])[2]")
    COMMENTS_INPUT = (By.TAG_NAME, "textarea")
    ASSIGN_BUTTON = (By.XPATH, "//button[normalize-space()='Assign']")

    CONFIRM_OK_BUTTON = (By.XPATH, "//button[normalize-space()='Ok']")
    SUCCESS_TOAST = (By.XPATH, "//p[contains(@class, 'oxd-text--toast-message')]")

    LEAVE_STATUS_DROPDOWN = (
        By.XPATH,
        "//label[text()='Show Leave with Status']/../following-sibling::div//div[@class='oxd-select-text-input']",
    )
    SCHEDULED_STATUS_OPTION = (By.XPATH, "//div[@role='option']//span[text()='Scheduled']")
    SEARCH_BUTTON = (By.XPATH, "//button[@type='submit']")

    def open_leave_module(self):
        self.click(self.LEAVE_MENU)

    def open_assign_leave(self):
        self.click(self.ASSIGN_LEAVE_TAB)

    def select_employee(self, hint_text):
        self.type_text(self.EMPLOYEE_INPUT, hint_text)
        self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, "//div[contains(., 'Searching')]"))
        )
        option = self.wait.until(EC.element_to_be_clickable(self.EMPLOYEE_OPTION))
        selected_name = option.text.strip()
        option.click()
        return selected_name

    def select_leave_type(self):
        self.click(self.LEAVE_TYPE_DROPDOWN)
        self.click(self.VACATION_LEAVE_OPTION)

    def assign_leave(self, employee_hint, from_date, to_date, comment):
        selected_employee = self.select_employee(employee_hint)
        self.select_leave_type()
        self.type_text(self.FROM_DATE_INPUT, from_date)
        self.type_text(self.TO_DATE_INPUT, to_date, press_tab=True)
        self.type_text(self.COMMENTS_INPUT, comment)
        self.click(self.ASSIGN_BUTTON)

        # Click OK if insufficient leave balance popup appears
        if self.is_visible(self.CONFIRM_OK_BUTTON, timeout=3):
            self.click(self.CONFIRM_OK_BUTTON)

        return selected_employee

    def get_success_message(self):
        return self.get_text(self.SUCCESS_TOAST)

    def verify_leave_in_records(self, employee_name):
        self.click(self.LEAVE_LIST_TAB)
        self.is_visible(self.LEAVE_LIST_HEADING)

        # Wait for default From Date and To Date filters to finish loading
        for _ in range(15):
            if self.get_value(self.FROM_DATE_INPUT) != "" and self.get_value(self.TO_DATE_INPUT) != "":
                break
            time.sleep(1)

        time.sleep(1)
        self.click(self.LEAVE_STATUS_DROPDOWN)
        self.click(self.SCHEDULED_STATUS_OPTION)
        time.sleep(1)
        self.click(self.SEARCH_BUTTON)
        record_locator = (
            By.XPATH,
            f"//div[@role='row']//div[normalize-space()='{employee_name}']",
        )
        return self.is_visible(record_locator)
