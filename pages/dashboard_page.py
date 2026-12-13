from selenium.webdriver.common.by import By

from pages.base_page import BasePage


# Page object for the Dashboard and left sidebar menu
class DashboardPage(BasePage):
    DASHBOARD_HEADING = (By.XPATH, "//h6[normalize-space()='Dashboard']")
    USER_DROPDOWN = (By.CLASS_NAME, "oxd-userdropdown-tab")
    LOGOUT_LINK = (By.XPATH, "//a[normalize-space()='Logout']")

    MAIN_MENU_ITEMS = [
        "Admin",
        "PIM",
        "Leave",
        "Time",
        "Recruitment",
        "My Info",
        "Performance",
        "Dashboard",
    ]

    def is_dashboard_displayed(self):
        return self.is_visible(self.DASHBOARD_HEADING)

    def logout(self):
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT_LINK)

    def is_menu_item_visible_and_clickable(self, menu_name):
        menu_locator = (By.XPATH, f"//span[text()='{menu_name}']")
        if not self.is_visible(menu_locator):
            return False
        if not self.is_clickable(menu_locator):
            return False
        self.click(menu_locator)
        return True
