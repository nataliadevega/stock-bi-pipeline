# Stock Market BI Pipeline
 
## Business Case
Monitor and analyze stock performance across sectors to support investment decision-making. The pipeline tracks price trends, trading volume, moving averages, and daily returns for 5 major tickers: AAPL, MSFT, GOOGL, JPM, and XOM.
 
## Pipeline Architecture
Data Source (Twelve Data API) → Extraction → Cleaning & Transformation → PostgreSQL → Visualization
 
## Project Structure
stock_bi_pipeline/
├── data/
│   ├── raw/          # raw API responses
│   └── processed/    # cleaned data + charts
├── src/
│   ├── extract.py    # fetch data from Twelve Data API
│   ├── transform.py  # clean and transform data
│   ├── load.py       # load into PostgreSQL
│   └── pipeline.py   # master script
├── notebooks/
│   └── analysis.ipynb # visualizations
├── logs/             # pipeline logs
├── run_pipeline.sh   # cron job script
├── requirements.txt
└── .env              # credentials (not pushed to GitHub)
 
## Setup Instructions
1. Clone the repository
2. Create a virtual environment: `python3 -m venv venv`
3. Activate it: `source venv/bin/activate`
4. Install dependencies: `pip3 install -r requirements.txt`
5. Create a `.env` file with your credentials (see .env structure below)
6. Run the pipeline: `python3 src/pipeline.py`
 
## .env Structure
TWELVE_DATA_KEY=your_key_here
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=stock_db
 
## Orchestration
The pipeline runs daily at 9am via a cron job defined in run_pipeline.sh.
 
## Visualizations
- Closing prices over time
- Trading volume by ticker
- AAPL moving averages (7 day and 30 day)
- Daily returns comparison