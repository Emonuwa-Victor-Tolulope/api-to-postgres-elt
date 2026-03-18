from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
import io
import csv

def get_data():
    url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
    parameters = {
    'start':'1',
    'limit':'5000',
    'convert':'USD'
    }
    headers = {
    'Accepts': 'application/json',
    'X-CMC_PRO_API_KEY': '5254aacb2b374506957008723f22c00c',
    }

    session = Session()
    session.headers.update(headers)

    try:
        response = session.get(url, params=parameters)
        data = json.loads(response.text)
        buffer=io.StringIO()
        writer=csv.writer(buffer)
        
        #Write header
        row=["name","symbol","date_added","circulating_supply","price","percent_chaange_1h"]
        writer.writerow(row)

        #Write rows
        for coin in data['data']:
            writer.writerow([
                coin['name'],
                coin['symbol'],
                coin['date_added'],
                coin['circulating_supply'],
                coin['quote']['USD']['price'],
                coin['quote']['USD']['percent_change_1h']        
        ])
        buffer.seek(0)
        return buffer
    except (ConnectionError, Timeout, TooManyRedirects) as e:
        return e