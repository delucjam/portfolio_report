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
    value_row = []
    raw_data_reader = csv.reader(response.text.splitlines(), delimiter=',')
    for row in raw_data_reader:
        all_rows.append(row)
    for i in all_rows[1]:
        value_row.append(i)
    print('all rows: ', all_rows)
    print('value rows: ', value_row)
    return value_row



thing = get_market_data(symbol='IBM', apikey='GNFFTHXIZ6KPEIUC')
nextthing = get_raw_data(thing)




