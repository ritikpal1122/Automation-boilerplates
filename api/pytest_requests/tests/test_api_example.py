from api.pytest_requests.utils.http_client import HttpClient


def test_get_posts(api_base_url):
    client = HttpClient(api_base_url)
    response = client.get("posts/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1


