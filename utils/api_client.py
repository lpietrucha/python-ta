import requests

class ApiClient:
    BASE_URL = "https://fakestoreapi.com"

    def get_products(self):
        response = requests.get(f"{self.BASE_URL}/products")
        return response
