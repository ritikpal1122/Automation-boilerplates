from pages.home_page import HomePage

def test_homepage_h1_exists(browser, base_url):
    browser.get(base_url)
    page = HomePage(browser)
    assert page.h1.text.strip() != ''
