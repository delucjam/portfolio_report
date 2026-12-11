#test_report.py

from src.portfolio_report_delucjam import report

mock_values = {'symbol': 'IBM', 'units': '10', 'cost': '3', 'latest_price': '6'}
mock_reader_dict = {'symbol': 'IBM', 'units': '10', 'cost': '3', 'latest_price': '6', 'book_value': 30.0,
                    'market_value': 60.0, 'gain_loss': 30.0, 'change': 1.0}
mock_file = ('symbol,units,cost,latest_price,book_value,market_value,gain_loss,change\n'
             'IBM,10,3,6,30.0,60.0,30.0,1.0\n')

def test_calc():
    r_dict = report.calculator(mock_values)
    assert r_dict == mock_reader_dict

def test_csv_writer(tmp_path):
    filename = tmp_path / 'test_writer.csv'
    writer = report.csv_writer(mock_reader_dict, filename)
    assert filename.read_text() == mock_file

