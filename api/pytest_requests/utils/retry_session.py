import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def create_retry_session(total: int = 3, backoff_factor: float = 0.2) -> requests.Session:
    session = requests.Session()
    retry = Retry(
        total=total,
        backoff_factor=backoff_factor,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=("GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"),
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session
