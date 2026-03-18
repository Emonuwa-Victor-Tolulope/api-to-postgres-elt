"""Gets sensistive infro from .env and stores in a dictionary
So as to connect to postgres database
"""

from dotenv import load_dotenv
import os
load_dotenv()
DB_CONFIG={"host":os.getenv("DB_HOST"),
           "name":os.getenv("DB_NAME"),
           "user":os.getenv("DB_USER"),
           "password":os.getenv("DB_PASSWORD"),
           "port":int(os.getenv("DB_PORT"))
           }
