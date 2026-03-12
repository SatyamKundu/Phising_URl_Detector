import requests

url = "http://127.0.0.1:5000/api/predict"

data = {
    "url": "http://secure-login-bank-update.com"
}

response = requests.post(url, json=data)
print(response.status_code)
print(response.json())