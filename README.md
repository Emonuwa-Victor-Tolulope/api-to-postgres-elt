CRYPTO API ELT PIPELINE

OVERVIEW
This project is an ELT (Extract, Load, Transform) data pipeline that ingests cryptocurrency market data from an external API and loads it into a PostgreSQL database for analysis.

The pipeline is designed to simulate a real-world data engineering workflow, including staging, deduplication, historical tracking, and upsert logic for current state data.

ARCHITECTURE

The pipeline follows a layered approach:

1. Extract:

   Data is pulled from a cryptocurrency API (CoinMarketCap).
   Raw JSON response is collected using Python (`requests`).

2. Load (Staging Layer):

   Raw data is loaded into a PostgreSQL staging table:'staging_crypto'
   No transformations are applied at this stage.

3. Transform:

   Data is cleaned and deduplicated.
   Latest records per cryptocurrency are selected using SQL (`DISTINCT ON`).

4. Load (Final Tables):

   Current Table ('crypto_current_price'):

   Stores the latest price per cryptocurrency
   Enforces 'UNIQUE(symbol)'
   Uses 'ON CONFLICT DO UPDATE' for upserts, to update relevant details/columns

   History Table ('crypto_prices_history'):

   Stores time-series data
   Tracks price changes over time


PROJECT STRUCTURE

elt_pipeline/
│
├── src/
│   ├── extract.py        # API data extraction
│   ├── load.py           # Load into PostgreSQL
│   ├── transform.py      # Data cleaning & deduplication
│   ├── connect.py        # Database connection
│   └── config.py         # Environment variables
│
├── sql/
│   ├── staging_crypto.sql
│   ├── crypto_current_price.sql
│   └── crypto_prices_history.sql
│
├── .env                  # Environment variables (not committed)
├── requirements.txt
└── README.md
