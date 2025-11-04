from mobile.appium.pages.login_page import LoginPage


def test_app_launches(driver):
    page = LoginPage(driver)
    assert page.is_loaded()


