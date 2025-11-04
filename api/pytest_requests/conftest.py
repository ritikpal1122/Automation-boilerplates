import os
import pytest

@pytest.fixture(scope='session')
def base_url():
    return os.environ.get('API_BASE_URL', 'https://httpbin.org')
