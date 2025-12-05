import requests

BASE_URL = "http://localhost:5000"

class API:
    def login(self, username, password):
        url = f"{BASE_URL}/auth/login"
        response = requests.post(url, json={
            "username": username,
            "password": password
        })
        return response.json(), response.status_code

    def get_books(self, token):
        url = f"{BASE_URL}/books"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(url, headers=headers)
        return response.json(), response.status_code

    def search_books(self, token, query):
        url = f"{BASE_URL}/books/search?query={query}"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(url, headers=headers)
        return response.json(), response.status_code
    
    def create_order(self, token, items):
        url = f"{BASE_URL}/orders/create"
        headers = {"Authorization": f"Bearer {token}"}
        payload = {"items": items}        
        response = requests.post(url, json=payload, headers=headers)
                
        try:
            data = response.json()
        except Exception:
            # if response is empty or not JSON
            data = {"error": response.text or "No response from server"}
        
        return data, response.status_code

    def update_book(self, token, book_id, data):
        url = f"{BASE_URL}/books/{book_id}"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.put(url, json=data, headers=headers)
        try:
            return response.json()
        except:
            return {"error": "Invalid response from server"}
        
    def add_book(self, token, data):
        url = f"{BASE_URL}/books/add"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(url, json=data, headers=headers)
        try:
            return response.json()
        except:
            return {"error": "Invalid response from server"}


    def get_customer_orders(self, token):
        url = f"{BASE_URL}/orders/mine"
        return requests.get(url, headers={"Authorization": f"Bearer {token}"}).json(), 200

    def get_customer_rentals(self, token):
        url = f"{BASE_URL}/rentals/mine"
        return requests.get(url, headers={"Authorization": f"Bearer {token}"}).json(), 200

    def return_rental(self, token, rental_id):
        url = f"{BASE_URL}/rentals/return/{rental_id}"
        return requests.put(url, headers={"Authorization": f"Bearer {token}"}).json(), 200
    
    def register_user(self, payload):
        url = f"{BASE_URL}/auth/register"
        response = requests.post(url, json=payload)
        return response.json(), response.status_code

    def get_all_orders(self, token):
        url = f"{BASE_URL}/orders/all"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(url, headers=headers)
        return response.json(), response.status_code

    def update_payment(self, token, order_id, new_status):
        url = f"{BASE_URL}/orders/payment/{order_id}"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.put(url, json={"payment_status": new_status}, headers=headers)
        return response.json(), response.status_code
