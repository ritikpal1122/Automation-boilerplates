import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def pytest_addoption(parser):
    parser.addoption("--base-url", action="store", default=os.environ.get("BASE_URL", "https://example.org"))
    parser.addoption("--headed", action="store_true", help="Run browser headed")


@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--base-url")


@pytest.fixture()
def browser(pytestconfig, request):
    options = Options()
    if not pytestconfig.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)

    yield driver

    # On failure, capture screenshot
    for call in getattr(request.node, "calls", []) or []:
        if call.when == "call" and call.excinfo is not None:
            os.makedirs("artifacts", exist_ok=True)
            driver.save_screenshot(os.path.join("artifacts", f"{request.node.name}.png"))
    driver.quit()
