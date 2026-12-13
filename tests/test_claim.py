import time
from datetime import datetime
import pytest

from pages.admin_page import AdminPage
from pages.claim_page import ClaimPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test initiating and submitting a claim request as an employee
@pytest.mark.order(10)
def test_initiate_and_submit_claim(driver):
    logger.info("Starting submit claim test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)
        admin_page = AdminPage(driver)
        claim_page = ClaimPage(driver)

        # Create a fresh employee user for the claim test
        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        emp_username = f"empuser{int(time.time())}"
        emp_password = "Password@123"
        admin_page.open_admin_menu()
        admin_page.create_user("a", emp_username, emp_password)
        assert "Success" in admin_page.get_success_message()
        dashboard_page.logout()

        # Log in as employee and submit a claim
        login_page.login(emp_username, emp_password)
        assert dashboard_page.is_dashboard_displayed(), "Employee login failed."

        claim_page.open_claim_module()
        claim_page.open_submit_claim()
        claim_page.create_claim("Business travel claim")

        today_str = datetime.today().strftime("%Y-%d-%m")
        claim_page.add_expense_and_submit(today_str, "250", "Travel expense")

        toast_text = claim_page.get_success_message()
        assert "Success" in toast_text, f"Claim submission failed: {toast_text}"
        logger.info(f"Claim submitted: {toast_text}")

        claim_page.open_my_claims()
        assert claim_page.is_claim_in_history(), "Submitted claim not found in My Claims."

        logger.info("Submit claim test passed.")
    except Exception as error:
        logger.error(f"Submit claim test failed: {error}")
        raise
