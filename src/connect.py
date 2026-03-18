# This file contains the function to connect to the PostgreSQL database using environment variables.

from config import DB_CONFIG
import psycopg2
conn= psycopg2.connect(host=DB_CONFIG["host"],
                       dbname=DB_CONFIG["name"],
                       user=DB_CONFIG["user"],
                       password=DB_CONFIG["password"],
                       port= DB_CONFIG["port"])
cursor=conn.cursor()