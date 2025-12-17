from utils.api_client import ApiClient

def test_get_products_returns_200():
    client = ApiClient()
    response = client.get_products()
    assert response.status_code == 200
