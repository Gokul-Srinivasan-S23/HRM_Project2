import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.excel_utils import get_login_data
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)

LOGIN_TEST_DATA = get_login_data("testData/LoginData.xlsx", "Sheet1")


# Test login with valid and invalid credentials from Excel
@pytest.mark.order(1)
def test_login_multiple_credentials(driver):
    logger.info("Starting login test with multiple credentials from Excel.")
    try:
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)

        for username, password, expected in LOGIN_TEST_DATA:
            logger.info(f"Testing username: {username} | Expected: {expected}")
            driver.get(ReadConfig.get_base_url())
            login_page.login(username, password)

            if expected == "Pass":
                assert dashboard_page.is_dashboard_displayed(), "Dashboard did not load for valid credentials."
                logger.info(f"Login passed for {username}. Performing logout.")
                dashboard_page.logout()
                assert login_page.is_username_ready(), "User was not redirected to login page after logout."
            else:
                error_text = login_page.get_error_message()
                assert "auth/login" in driver.current_url, "Invalid login did not stay on login page."
                assert error_text == "Invalid credentials", f"Unexpected error message: {error_text}"
                logger.info(f"Invalid login rejected for {username}: {error_text}")

        logger.info("Login test passed for all datasets.")
    except Exception as error:
        logger.error(f"Login test failed: {error}")
        raise
