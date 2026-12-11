#test_portfolio.py

from src.portfolio_report_delucjam import portfolio

mock_text = ('symbol,open,high,low,price,volume,latestDay,previousClose,change,changePercent\n'
             'IBM,5,7,4,6,10,2026-12-07,3,-2.5300,-0.9349%')

mock_values = {'symbol': 'IBM', 'units': '10', 'cost': '3', 'latest_price': '6'}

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



