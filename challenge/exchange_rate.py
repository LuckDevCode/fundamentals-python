import requests, os

user_from = "BRL"
user_to = "USD"
user_amount = "100"

EXCHANGE_ACCESS_KEY = os.getenv("EXCHANGE_ACCESS_KEY")
url = "https://api.exchangerate.host/convert"

params = {
    "access_key": EXCHANGE_ACCESS_KEY,
    "from": user_from,
    "to": user_to,
    "amount": user_amount
}

response = requests.get(url, params=params)
response_json = response.json()

print("Source: ", user_from)
print("Target: ", user_to)
print(f'Current value: {round(float(user_amount), 2)} {user_from}')
print(f'Converted value: {round(response_json['result'], 2)} {user_to}')
