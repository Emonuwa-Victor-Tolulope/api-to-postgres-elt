from src.extract import get_data
from src.load import load_data
from src.add_logger import setup_logger
from src.track_pipeline import track_start_pipeline,track_end_pipeline
logger= setup_logger()

def main():
    try:
        buffer= get_data()
        logger.info("Data extracted from API")
        
        run_id= track_start_pipeline()
        logger.info("Tracking loading started")

        no_of_rows_loaded= load_data(buffer)
        logger.info(f"{no_of_rows_loaded} rows loaded into database")

        track_end_pipeline(no_of_rows_loaded,run_id)
        logger.info("Tracking loading ended")

        logger.info("Pipeline executed successfully")
    except Exception as e:
        logger.error(f"Exception: {e}")
        raise
    