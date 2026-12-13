from selenium.webdriver.common.by import By

from pages.base_page import BasePage


# Page object for My Info and its sub-menu tabs
class MyInfoPage(BasePage):
    MY_INFO_MENU = (By.XPATH, "//span[text()='My Info']")

    # Sub-menu tab names and their expected page headings
    SUB_MENU_HEADINGS = {
        "Personal Details": "Personal Details",
        "Contact Details": "Contact Details",
        "Emergency Contacts": "Assigned Emergency Contacts",
        "Dependents": "Assigned Dependents",
        "Immigration": "Assigned Immigration Records",
        "Job": "Job Details",
        "Salary": "Assigned Salary Components",
        "Report-to": "Assigned Supervisors",
        "Qualifications": "Work Experience",
        "Memberships": "Assigned Memberships",
    }

    def open_my_info(self):
        self.click(self.MY_INFO_MENU)

    def open_and_verify_sub_menu(self, tab_name, expected_heading):
        tab_locator = (By.XPATH, f"//a[normalize-space()='{tab_name}']")
        heading_locator = (By.XPATH, f"//h6[normalize-space()='{expected_heading}']")

        if not self.is_visible(tab_locator) or not self.is_clickable(tab_locator):
            return False

        self.click(tab_locator)
        return self.is_visible(heading_locator)
