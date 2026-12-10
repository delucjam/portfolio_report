#test_portfolio.py

import portfolio

mock_text = ('symbol,open,high,low,price,volume,latestDay,previousClose,change,changePercent\n'
             'IBM,5,7,4,6,10,2026-12-07,3,-2.5300,-0.9349%')

mock_values = {'symbol': 'IBM', 'units': '10', 'cost': '3', 'latest_price': '6'}
mock_reader_dict = {'symbol': 'IBM', 'units': '10', 'cost': '3', 'latest_price': '6', 'book_value': 30.0,
                    'market_value': 60.0, 'gain_loss': 30.0, 'change': 1.0}
mock_file = ('symbol,units,cost,latest_price,book_value,market_value,gain_loss,change,'
             'IBM,6903671,286.1900,283.5900,1975761603.49,1957812058.8899999,-17949544.600000143,-0.009084873685314025')

url = 'https://www.alphavantage.co/query?'

api_key = 'C616Z7QX2JGSUYBN'

def test_get_market_correct_url(requests_mock):
    requests_mock.get(url, status_code=200)
    response = portfolio.get_market_data('IBM', api_key)
    assert response.status_code == 200

def test_get_market_response_text(requests_mock):
    requests_mock.get(url, text= mock_text)
    response = portfolio.get_market_data('IBM', api_key)
    assert response.text == mock_text

def test_check_raw_data_values(requests_mock):
    requests_mock.get(url, text=mock_text)
    response = portfolio.get_market_data('IBM', api_key)
    raw_data_values = portfolio.get_raw_data(response)
    assert raw_data_values == mock_values

def test_calc():
    r_dict = portfolio.calculator(mock_values)
    assert r_dict == mock_reader_dict

def test_csv_writer(tmp_path):
    filename = tmp_path / 'test_writer.csv'
    writer = portfolio.csv_writer(mock_reader_dict, filename)
    assert filename.read_text() == mock_file



