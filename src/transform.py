import pandas as pd

def transform():
    df = pd.read_csv('data/raw/stock_data.csv')

    df['date'] = pd.to_datetime(df['date'])
    df['open'] = pd.to_numeric(df['open'], errors='coerce')
    df['high'] = pd.to_numeric(df['high'], errors='coerce')
    df['low'] = pd.to_numeric(df['low'], errors='coerce')
    df['close'] = pd.to_numeric(df['close'], errors='coerce')
    df['volume'] = pd.to_numeric(df['volume'], errors='coerce')

    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    df['daily_return'] = df.groupby('ticker')['close'].pct_change()
    df['moving_average_7'] = df.groupby('ticker')['close'].transform(lambda x: x.rolling(7).mean())
    df['moving_average_30'] = df.groupby('ticker')['close'].transform(lambda x: x.rolling(30).mean())

    df.sort_values(['ticker','date'], inplace=True)

    df.to_csv('data/processed/stock_data_processed.csv', index=False)
    print('Saved to data/processed/stock_data_processed.csv')
    return df

if __name__ == "__main__":
    transform()