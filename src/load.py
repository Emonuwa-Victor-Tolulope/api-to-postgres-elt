#Loads data from api into postgres using a buffer and copy_expert.
from src.connect import conn, cursor

def load_data(buffer):
    cursor.execute("SELECT COUNT(*) FROM staging_crypto")
    before= cursor.fetchone()[0]
    query= """COPY staging_crypto
            (name,symbol,date_added,circulating_supply,price,percent_change_1h)
            FROM STDIN WITH CSV HEADER"""
    cursor.copy_expert(query,buffer)
    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM staging_crypto")
    after= cursor.fetchone()[0]
    no_of_rows_loaded= (after - before) #Gets the number of rows loaded into postgres
    return int(no_of_rows_loaded)