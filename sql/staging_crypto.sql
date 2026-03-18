"""
Staging table is created and the data type is set as 'text' so that raw data can
be loaded directly into the table without encountering data type problems that may
break the pipeline.
"""

CREATE TABLE staging_crypto(
    name TEXT,
    symbol TEXT,
    date_added TEXT,
    circulating_supply TEXT,
    price TEXT,
    percent_change_1h TEXT
);