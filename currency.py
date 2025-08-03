import requests

API_KEY = 'fca_live_vaiuFKAlI33DNaHxFidDHLGz7nGWskEp2e3GSXc5'
BASE_URL = f'https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}'

CURRENCIES = ["USD", "EUR", "AUD", "CAD", "BRL", "GBP"]

def convert_currency(base):
    currencies = ",".join(CURRENCIES) # 'USD,EUR,GBP,AUD,CAD'
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"

    try:
        response = requests.get(url) #json 
        data = response.json() # dictionary
        return data["data"] # {"data": {"USD": 1.0, "EUR": 0.85, ...}}, temos que acessar data para retornar apenas os valores dentro das chaves

    except:
        print("Invalid currency.")
        return None

while True:    
    base = input("Enter the base currency (q for quit): ").upper()

    if base == "Q":
        break

    data = convert_currency(base)
    if not data: # if data is nan
        continue

    del data[base]
    for ticker, value in data.items():
        print(f"{ticker}: {value}")