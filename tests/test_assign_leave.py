from datetime import datetime, timedelta
import pytest

from pages.leave_page import LeavePage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test assigning leave to an employee and checking it in Leave List
@pytest.mark.order(9)
def test_assign_leave_and_verify(driver):
    logger.info("Starting assign leave test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        leave_page = LeavePage(driver)

        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        leave_page.open_leave_module()

        today = datetime.today()
        employee_name = ""
        success_text = ""

        # Try upcoming weekdays until an available working day is found
        for days_ahead in range(1, 30):
            candidate = today + timedelta(days=days_ahead)
            if candidate.weekday() >= 5:
                continue
            date_str = candidate.strftime("%Y-%d-%m")

            leave_page.open_assign_leave()
            logger.info(f"Trying leave assignment for date: {date_str}")
            employee_name = leave_page.assign_leave("a", date_str, date_str, "Annual leave test")
            success_text = leave_page.get_success_message()
            if "Successfully Saved" in success_text:
                break

        assert "Successfully Saved" in success_text, f"Leave assignment failed: {success_text}"
        logger.info(f"Leave assigned for employee: {employee_name}")

        assert leave_page.verify_leave_in_records(employee_name), (
            "Assigned leave was not found in Leave List records."
        )
        logger.info("Assign leave test passed.")
    except Exception as error:
        logger.error(f"Assign leave test failed: {error}")
        raise
