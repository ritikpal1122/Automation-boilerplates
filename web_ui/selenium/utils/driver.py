from selenium.webdriver.chrome.options import Options as ChromeOptions


def default_chrome_options(headless: bool = False) -> ChromeOptions:
    options = ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return options


