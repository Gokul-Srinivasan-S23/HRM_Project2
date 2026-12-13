import pytest

from pages.admin_page import AdminPage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test searching for the newly created user in Admin user list
@pytest.mark.order(6)
def test_verify_created_user_in_list(driver, created_user):
    logger.info("Starting verify user in list test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        admin_page = AdminPage(driver)

        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        admin_page.open_admin_menu()

        target_username = created_user["username"]
        admin_page.search_user(target_username)
        assert admin_page.is_user_present_in_table(target_username), (
            f"User '{target_username}' not found in Admin user list."
        )

        logger.info(f"Verify user test passed for '{target_username}'.")
    except Exception as error:
        logger.error(f"Verify user test failed: {error}")
        raise
