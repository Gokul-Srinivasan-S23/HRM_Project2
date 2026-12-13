import pytest

from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test Forgot Password link and reset request submission
@pytest.mark.order(7)
def test_forgot_password_functionality(driver, created_user):
    logger.info("Starting forgot password test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        forgot_page = ForgotPasswordPage(driver)

        login_page.click_forgot_password()
        assert "requestPasswordResetCode" in driver.current_url, "Did not open Forgot Password page."

        username = created_user.get("username", ReadConfig.get_username())
        forgot_page.request_password_reset(username)

        confirmation = forgot_page.get_confirmation_message()
        logger.info(f"Forgot password response: {confirmation}")
        assert "reset" in confirmation.lower(), f"Unexpected reset message: {confirmation}"
        assert "sendPasswordReset" in driver.current_url, "User was not redirected after reset."

        logger.info("Forgot password test passed.")
    except Exception as error:
        logger.error(f"Forgot password test failed: {error}")
        raise
