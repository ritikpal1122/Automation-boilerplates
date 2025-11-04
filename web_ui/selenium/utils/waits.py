from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT_SECONDS = 10

def wait_for_visible(driver, locator, timeout: int = DEFAULT_TIMEOUT_SECONDS):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
