from utils.http_client import HttpClient

def test_get_status_200(base_url):
    client = HttpClient(base_url)
    res = client.get('/status/200')
    assert res.status_code == 200


def test_echo_json(base_url):
    client = HttpClient(base_url)
    payload = {"hello": "world"}
    res = client.post('/anything', json=payload)
    assert res.status_code == 200
    assert res.json().get('json') == payload
