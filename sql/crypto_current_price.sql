"""
Creating a table that stores the current price of cryptocurrencies
"""

CREATE TABLE crypto_current_price(
    name TEXT,
    symbol TEXT UNIQUE,
    date_added TIMESTAMPTZ,
    circulating_supply NUMERIC,
    price NUMERIC,
    percent_change_1h NUMERIC
);

"""
INSERTING INTO 'crypto_current_price'. Using DISTINCT ON(symbol) and ORDERING BY symbol and date_added DESC
to ensure no duplicates from staging_crypto is inserted into the table. The relevenat details(price etc) is upserted
on conflicting symbol so that it reflects the current/present details(only when the price changes).
"""
INSERT INTO crypto_current_price
SELECT DISTINCT ON (symbol)
       name,
       symbol,
       date_added::TIMESTAMPTZ,
       circulating_supply::NUMERIC,
       price::NUMERIC,
       percent_change_1h::NUMERIC
FROM staging_crypto
ORDER BY symbol, date_added DESC
ON CONFLICT (symbol)
DO UPDATE SET 
    name = EXCLUDED.name,
    date_added = EXCLUDED.date_added,
    circulating_supply = EXCLUDED.circulating_supply,
    price = EXCLUDED.price,
    percent_change_1h = EXCLUDED.percent_change_1h
WHERE crypto_current_price.price IS DISTINCT FROM EXCLUDED.price;