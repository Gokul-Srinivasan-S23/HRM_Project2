from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


# Page object for the Claim module
class ClaimPage(BasePage):
    CLAIM_MENU = (By.XPATH, "//span[text()='Claim']")
    SUBMIT_CLAIM_TAB = (By.XPATH, "//a[text()='Submit Claim']")
    MY_CLAIMS_TAB = (By.XPATH, "//a[text()='My Claims']")

    EVENT_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[1]")
    FIRST_OPTION = (By.XPATH, "(//div[@role='option'])[2]")
    CURRENCY_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[2]")
    REMARKS_TEXTAREA = (By.TAG_NAME, "textarea")
    CREATE_BUTTON = (By.XPATH, "//button[normalize-space()='Create']")

    # Expense dialog locators
    ADD_EXPENSE_BUTTON = (By.XPATH, "(//button[normalize-space()='Add'])[1]")
    EXPENSE_DIALOG = (By.XPATH, "//div[contains(@class, 'oxd-dialog-container')]")
    EXPENSE_TYPE_DROPDOWN = (
        By.XPATH,
        "//div[@role='dialog']//div[@class='oxd-select-text-input']",
    )
    EXPENSE_DATE_INPUT = (
        By.XPATH,
        "//div[@role='dialog']//input[@placeholder='yyyy-dd-mm']",
    )
    EXPENSE_AMOUNT_INPUT = (
        By.XPATH,
        "//div[@role='dialog']//label[text()='Amount']/../following-sibling::div//input",
    )
    EXPENSE_NOTE_INPUT = (By.XPATH, "//div[@role='dialog']//textarea")
    SAVE_EXPENSE_BUTTON = (By.XPATH, "//div[@role='dialog']//button[@type='submit']")

    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Submit']")
    SUCCESS_TOAST = (By.XPATH, "//p[contains(@class, 'oxd-text--toast-message')]")
    CLAIM_ROWS = (By.XPATH, "//div[contains(@class, 'oxd-table-card')]")

    def open_claim_module(self):
        self.click(self.CLAIM_MENU)

    def open_submit_claim(self):
        self.click(self.SUBMIT_CLAIM_TAB)

    def create_claim(self, remarks):
        self.click(self.EVENT_DROPDOWN)
        self.click(self.FIRST_OPTION)

        self.click(self.CURRENCY_DROPDOWN)
        self.click(self.FIRST_OPTION)

        self.type_text(self.REMARKS_TEXTAREA, remarks)
        self.click(self.CREATE_BUTTON)

        # Wait until the claim details page URL opens
        self.wait.until(EC.url_contains("/claim/submitClaim/id/"))

    def add_expense_and_submit(self, expense_date, amount, note):
        self.click(self.ADD_EXPENSE_BUTTON)
        self.click(self.EXPENSE_TYPE_DROPDOWN)
        self.click(self.FIRST_OPTION)
        self.type_text(self.EXPENSE_DATE_INPUT, expense_date)
        self.type_text(self.EXPENSE_AMOUNT_INPUT, amount)
        self.type_text(self.EXPENSE_NOTE_INPUT, note)
        self.click(self.SAVE_EXPENSE_BUTTON)

        # Wait for the popup to close, then scroll down and click Submit
        self.wait.until(EC.invisibility_of_element_located(self.EXPENSE_DIALOG))
        submit_btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
        submit_btn.click()

    def get_success_message(self):
        return self.get_text(self.SUCCESS_TOAST)

    def open_my_claims(self):
        self.click(self.MY_CLAIMS_TAB)

    def is_claim_in_history(self):
        return self.is_visible(self.CLAIM_ROWS)
