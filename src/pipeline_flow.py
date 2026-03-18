#Defines the main function that shows the workflow of the pipeline

from src.extract import get_data
from src.load import load_data
from src.add_logger import setup_logger
from src.track_pipeline import track_start_pipeline,track_end_pipeline
logger= setup_logger()

def main():
    try:
        #Extracts data from the API and logs 
        buffer= get_data()
        logger.info("Data extracted from API")
        
        #Tracks the start of pipeline loading and records it into metadata table in postgress
        #Returns the run_id
        run_id= track_start_pipeline()
        logger.info("Tracking loading started")
        
        #Loads the data into postgres and returns the number of data loaded
        no_of_rows_loaded= load_data(buffer)
        logger.info(f"{no_of_rows_loaded} rows loaded into database")

        #Tracks the end of the pipeline loading and records it into metadata table in postgres
        track_end_pipeline(no_of_rows_loaded,run_id)
        logger.info("Tracking loading ended")

        logger.info("Pipeline executed successfully")
    except Exception as e:
        logger.error(f"Exception: {e}")
        raise
    