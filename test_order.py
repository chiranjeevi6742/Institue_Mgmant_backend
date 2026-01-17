import requests

try:
    resp = requests.post("http://localhost:8000/payments/create-order", json={"amount": 4900, "currency": "INR"})
    print(f"Status: {resp.status_code}")
    print(f"Body: {resp.text}")
except Exception as e:
    print(f"Request failed: {e}")
