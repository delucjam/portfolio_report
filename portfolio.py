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

def csv_writer(fields, file_name):
    with open(file_name, 'w', newline='') as csvfile:
        headers = [fields.keys()]
        csvwriter = csv.writer(csvfile, delimiter=',')
        csvwriter.writerows(headers)
        csvwriter.writerow(fields.values())
        
def csv_reader(file_name):
    reader_dictionary = {}
    with open(file_name, newline='') as csvfile:
        csvreader = csv.DictReader(csvfile, delimiter=',')
        for row in csvreader:
            reader_dictionary.update(row)
    return reader_dictionary
       
def calculator(reader_dictionary):
    book_value = float(reader_dictionary['units']) * float(reader_dictionary['cost'])
    market_value = float(reader_dictionary['units']) * float(reader_dictionary['latest_price'])
    gain_loss = market_value - book_value
    change = gain_loss / book_value
    reader_dictionary.update({'book_value': book_value, 'market_value': market_value, 'gain_loss': gain_loss, 'change': change})
    return reader_dictionary






