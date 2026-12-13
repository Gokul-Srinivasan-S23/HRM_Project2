import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test visibility and clickability of main sidebar menu items
@pytest.mark.order(4)
def test_main_menu_items(driver):
    logger.info("Starting main menu items test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)

        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        assert dashboard_page.is_dashboard_displayed(), "Admin login failed."

        for menu_name in dashboard_page.MAIN_MENU_ITEMS:
            assert dashboard_page.is_menu_item_visible_and_clickable(menu_name), (
                f"Menu item '{menu_name}' is not visible or clickable."
            )
            logger.info(f"Verified menu item: {menu_name}")

        logger.info("Main menu items test passed.")
    except Exception as error:
        logger.error(f"Main menu test failed: {error}")
        raise
