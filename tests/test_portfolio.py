#test_portfolio.py

import portfolio

def test_get_market_data_wrong_url(requests_mock):
    url = 'https://www.alphavantage.co/query?'
    requests_mock.get(url, status_code=200)
    response = portfolio.get_market_data('IBM', 'GNFFTHXIZ6KPEIUC')
    assert response.status_code == 200