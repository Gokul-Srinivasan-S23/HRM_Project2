import pytest

from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test that the home page URL loads without errors
@pytest.mark.order(2)
def test_home_url_accessible(driver):
    logger.info("Starting home URL accessibility test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)

        assert "orangehrmlive.com" in driver.current_url.lower(), "URL does not match OrangeHRM."
        assert "OrangeHRM" in driver.title, f"Unexpected page title: {driver.title}"
        assert login_page.is_username_ready(), "Home page did not load properly."

        logger.info("Home URL accessibility test passed.")
    except Exception as error:
        logger.error(f"Home URL test failed: {error}")
        raise
