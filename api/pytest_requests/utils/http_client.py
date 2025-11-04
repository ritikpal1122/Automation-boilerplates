import requests
from .retry_session import create_retry_session

class HttpClient:
    def __init__(self, base_url: str, session: requests.Session | None = None):
        self.base_url = base_url.rstrip('/')
        self.session = session or create_retry_session()

    def url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs):
        return self.session.get(self.url(path), **kwargs)

    def post(self, path: str, json: dict | None = None, **kwargs):
        return self.session.post(self.url(path), json=json, **kwargs)
