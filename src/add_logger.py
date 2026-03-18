# This module sets up a logger for the crypto ELT pipeline.
# The logger helps track pipeline events, errors, and info messages.

import logging
import os
from datetime import datetime

def setup_logger():
    """
    Sets up and returns a logger for the pipeline.

    - Creates a 'logs' directory if it doesn't exist.
    - Creates a log file named with the current date for easier debugging.
    - Configures logging to include timestamp, log level, and message.

    Returns:
        logging.Logger: Configured logger object for use in pipeline modules.
    """
    
    #Creates a file for log if not already exists
    os.makedirs("logs",exist_ok=True)
    
    #Creates filename to reflect date and time, so log is easier to debug
    log_filename = f"logs/pipeline_{datetime.now().strftime('%Y_%m_%d')}.log"
    
    #Creating log configuration
    logging.basicConfig(
        filename= log_filename,
        level=logging.INFO,
        format="%(asctime)s-%(levelname)s-%(message)s"
    )
    return logging.getLogger()