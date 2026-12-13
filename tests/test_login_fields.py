import pytest

from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test that username and password fields are visible and enabled
@pytest.mark.order(3)
def test_login_fields_presence(driver):
    logger.info("Starting login fields visibility test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)

        assert login_page.is_username_ready(), "Username field is not visible or enabled."
        assert login_page.is_password_ready(), "Password field is not visible or enabled."
        assert login_page.is_login_button_visible(), "Login button is not visible."

        logger.info("Login fields test passed.")
    except Exception as error:
        logger.error(f"Login fields test failed: {error}")
        raise
