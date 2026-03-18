import logging
import os
from datetime import datetime

def setup_logger():
    os.makedirs("logs",exist_ok=True)
    log_filename = f"logs/pipeline_{datetime.now().strftime('%Y_%m_%d')}.log"
    logging.basicConfig(
        filename= log_filename,
        level=logging.INFO,
        format="%(asctime)s-%(levelname)s-%(message)s"
    )
    return logging.getLogger()