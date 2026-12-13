import pytest

from pages.login_page import LoginPage
from pages.my_info_page import MyInfoPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test visibility and clickability of sub-menu tabs under My Info
@pytest.mark.order(8)
def test_my_info_sub_menu_items(driver):
    logger.info("Starting My Info sub-menu test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        my_info_page = MyInfoPage(driver)

        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        my_info_page.open_my_info()

        for tab_name, heading_text in my_info_page.SUB_MENU_HEADINGS.items():
            opened = my_info_page.open_and_verify_sub_menu(tab_name, heading_text)
            assert opened, f"My Info tab '{tab_name}' did not open '{heading_text}'."
            logger.info(f"Verified My Info tab: {tab_name}")

        logger.info("My Info sub-menu test passed.")
    except Exception as error:
        logger.error(f"My Info test failed: {error}")
        raise
