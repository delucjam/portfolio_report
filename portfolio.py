#portfolio.py

import requests
import csv

def get_market_data(symbol='', apikey=''):
    url = 'https://www.alphavantage.co/query?'
    args = {"function": "GLOBAL_QUOTE", "symbol": symbol, "datatype": "csv", "apikey": apikey}
    response = requests.get(url, params=args, timeout=3)
    response.raise_for_status()
    return response

def get_raw_data(response):
    all_rows = []
    value_list = []
    raw_data_reader = csv.reader(response.text.splitlines(), delimiter=',')
    for row in raw_data_reader:
        all_rows.append(row)
    for i in all_rows[1]:
            value_list.append(i)
    filtered_value_list = [value_list[0], value_list[5], value_list[7], value_list[4]]
    headers = ['symbol', 'units', 'cost', 'latest_price']
    input_dictionary = dict(zip(headers, filtered_value_list))
    return input_dictionary





