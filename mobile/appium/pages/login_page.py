from appium.webdriver.webdriver import WebDriver


class LoginPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def is_loaded(self) -> bool:
        # Placeholder implementation
        return True


