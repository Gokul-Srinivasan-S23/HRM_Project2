import time
import pytest

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.logger import get_logger
from utilities.read_config import ReadConfig

logger = get_logger(__name__)


# Test creating a new user in Admin and logging in with that user
@pytest.mark.order(5)
def test_create_new_user_and_login(driver, created_user):
    logger.info("Starting create user and login test.")
    try:
        driver.get(ReadConfig.get_base_url())
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)
        admin_page = AdminPage(driver)

        login_page.login(ReadConfig.get_username(), ReadConfig.get_password())
        assert dashboard_page.is_dashboard_displayed(), "Admin login failed."

        new_username = f"empuser{int(time.time())}"
        new_password = "Password@123"

        admin_page.open_admin_menu()
        admin_page.create_user("a", new_username, new_password)

        success_text = admin_page.get_success_message()
        assert "Success" in success_text, f"User creation failed: {success_text}"
        created_user["username"] = new_username
        created_user["password"] = new_password
        logger.info(f"Created new user: {new_username}")

        # Log out and verify login with the new user
        dashboard_page.logout()
        assert login_page.is_username_ready(), "Login page did not load after logout."
        time.sleep(1)
        login_page.login(new_username, new_password)
        assert dashboard_page.is_dashboard_displayed(), "Newly created user could not log in."

        logger.info("Create user and login test passed.")
    except Exception as error:
        logger.error(f"Create user test failed: {error}")
        raise
