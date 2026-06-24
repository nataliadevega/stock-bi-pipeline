import requests
import pandas as pd
from dotenv import load_dotenv
import os
import time

load_dotenv()

API_KEY = '6f2367b0c21c4ed391da7b36c14945f0'
TICKERS = ["AAPL", "MSFT", "GOOGL", 'JPM', 'XOM']

def fetch_daily(ticker):
    url = 'https://api.twelvedata.com/time_series'
    params = {
        'symbol': ticker,
        'interval': '1day',
        'outputsize': 90,
        'apikey': API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()

    if 'values' not in data:
        print(f'Error fetching {ticker}: {data}')
        return None

    df = pd.DataFrame(data['values'])
    df.columns = ['date', 'open', 'high', 'low', 'close', 'volume']
    df['ticker'] = ticker
    return df

def extract_all():
    all_data = []
    for ticker in TICKERS:
        print(f'Fetching {ticker}...')
        df = fetch_daily(ticker)
        if df is not None:
            all_data.append(df)
        time.sleep(15)

    if not all_data:
        print('No data fetched.')
        return None

    combined = pd.concat(all_data, ignore_index=True)
    combined.to_csv('data/raw/stock_data.csv', index=False)
    print('Saved to data/raw/stock_data.csv')
    return combined

if __name__ == "__main__":
    extract_all()    


        