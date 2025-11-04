import os
import pytest
from appium import webdriver

@pytest.fixture(scope='session')
def appium_server_url():
    return os.environ.get('APPIUM_SERVER_URL', 'http://127.0.0.1:4723')

@pytest.fixture(scope='session')
def capabilities():
    return {
        "platformName": os.environ.get('PLATFORM_NAME', 'Android'),
        "app": os.environ.get('APP_PATH', ''),
        "automationName": os.environ.get('AUTOMATION_NAME', 'UiAutomator2'),
    }

@pytest.fixture()
def driver(appium_server_url, capabilities):
    drv = webdriver.Remote(appium_server_url, capabilities)
    yield drv
    drv.quit()
