import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from utilities.read_config import ReadConfig


# Add --browser option to run tests on Chrome, Firefox, or Edge
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=ReadConfig.get_browser(),
        help="Browser name: chrome, firefox, or edge",
    )


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser").lower()

    if browser == "chrome":
        options = Options()
        options.add_argument("--disable-notifications")
        driver_instance = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options,
        )
    elif browser == "firefox":
        driver_instance = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )
    elif browser == "edge":
        driver_instance = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install())
        )
    else:
        raise Exception("Unsupported browser: " + browser)

    driver_instance.maximize_window()
    driver_instance.set_page_load_timeout(60)

    yield driver_instance

    # Close the browser after each test finishes
    driver_instance.quit()


# Share created user credentials between tests in the same run
@pytest.fixture(scope="session")
def created_user():
    return {}
