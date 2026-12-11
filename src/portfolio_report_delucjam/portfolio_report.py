#portfolio_report.py

import portfolio
import report
import argparse

parser = argparse.ArgumentParser(description='Calculates portfolio performance metrics and outputs the data in a .csv file')
parser.add_argument('company', type=str, help='The company stock symbol. Example: for Apple, their stock symbol is AAPL')
parser.add_argument('api_key', type=str, help='The api key for Alpha Vantage API')
args = parser.parse_args()

company = args.company
api_key = args.api_key

market_data = portfolio.get_market_data(company, api_key)
input_data = portfolio.get_raw_data(market_data)
write_input_csv = report.csv_writer(input_data, 'input_data.csv')
read_input_csv = report.csv_reader('input_data.csv')
calculation_data = report.calculator(read_input_csv)
write_output_csv = report.csv_writer(calculation_data, 'output_data.csv')
