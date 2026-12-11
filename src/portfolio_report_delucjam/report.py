#report.py

import csv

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
    reader_dictionary.update \
        ({'book_value': book_value, 'market_value': market_value, 'gain_loss': gain_loss, 'change': change})
    return reader_dictionary