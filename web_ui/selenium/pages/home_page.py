from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def h1(self):
        return self.driver.find_element(By.TAG_NAME, "h1")
