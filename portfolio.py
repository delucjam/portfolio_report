#portfolio.py

import requests

def get_market_data(symbol='', apikey=''):
    url = 'https://www.alphavantage.co/query?'
    args = {"function": "GLOBAL_QUOTE", "symbol": symbol, "datatype": "csv", "apikey": apikey}
    response = requests.get(url, params=args, timeout=3)
    response.raise_for_status()
    return response
