from extract import fetch_daily, extract_all
from transform import transform
from load import load

if __name__ == "__main__":
    print("Starting ETL pipeline...")
    extract_all()
    transform()
    load()
    print("ETL pipeline completed.")