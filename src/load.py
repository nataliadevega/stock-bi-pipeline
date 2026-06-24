import pandas as pd
from sqlalchemy import create_engine
import os

DB_USER = 'postgres'
DB_PASSWORD = '657991622nati'
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'stock_db'

def load():
    df = pd.read_csv('data/processed/stock_data_processed.csv')

    engine = create_engine(f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

    df.to_sql('stock_data', engine, if_exists='replace', index=False)
    print('Data loaded into PostgreSQL database.')


if __name__ == "__main__":
     load()