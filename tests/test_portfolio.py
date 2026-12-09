#test_portfolio.py

import portfolio

mock_text = ('symbol,open,high,low,price,volume,latestDay,previousClose,change,changePercent\n'
             'IBM,279.0200,281.0000,267.2550,268.0800,5840446,2026-12-07,270.6100,-2.5300,-0.9349%')

mock_values = ['IBM', '279.0200', '281.0000', '267.2550', '268.0800', '5840446',
               '2026-12-07', '270.6100', '-2.5300', '-0.9349%']

def test_get_market_correct_url(requests_mock):
    url = 'https://www.alphavantage.co/query?'
    requests_mock.get(url, status_code=200)
    response = portfolio.get_market_data('IBM', 'GNFFTHXIZ6KPEIUC')
    assert response.status_code == 200

def test_get_market_response_text(requests_mock):
    url = 'https://www.alphavantage.co/query?'
    requests_mock.get(url, text= mock_text)
    response = portfolio.get_market_data('IBM', 'GNFFTHXIZ6KPEIUC')
    assert response.text == mock_text

def test_check_raw_data_values(requests_mock):
    url = 'https://www.alphavantage.co/query?'
    requests_mock.get(url, text=mock_text)
    response = portfolio.get_market_data('IBM', 'GNFFTHXIZ6KPEIUC')
    raw_data_values = portfolio.get_raw_data(response)
    assert raw_data_values == mock_values

