"""
Table 'crypto_prices_history' is created to store the prices of various crypto and their prices.
The data type 'Numeric' is used because crypto often involves large numbers and 'Numeric' can accommodate
large values including floats and negative numbers.
"""

CREATE TABLE crypto_prices_history(
    name TEXT,
    symbol TEXT,
    date_added TIMESTAMPTZ,
    circulating_supply NUMERIC,
    price NUMERIC,
    percent_change_1h NUMERIC
);

"""
Inserting values from 'staging_crypto' and converting data types from 'text' in staging_crypto
to the appropriate date types that can be used for analysis and aggregations in cryypto_prices_history
"""
INSERT INTO crypto_prices_history
SELECT name,
symbol,
date_added::TIMESTAMPTZ,
circulating_supply::NUMERIC,
price::NUMERIC,
percent_change_1h::NUMERIC
FROM staging_crypto;
