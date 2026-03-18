from src.connect import conn
def track_start_pipeline():
    """
    This function tracks the start of the pipeline loading
    and stores in a metadata table in postgres
    """
    with conn.cursor() as cursor:
        cursor.execute("""INSERT INTO pipeline_runs
                   (pipeline_name,start_time,status)
                   VALUES
                   ('crypto_api_pipeline',NOW(),'RUNNING')
                   RETURNING run_id
                   """)
        run_id =cursor.fetchone()[0]
    conn.commit()
    return run_id

def track_end_pipeline(no_of_rows_loaded,run_id):
    """This function tracks the end of the pipeline loading
    and stores in a metadata table in postgres"""
    with conn.cursor() as cursor:
        cursor.execute(""" UPDATE pipeline_runs
                   SET end_time= NOW(),
                   status='SUCCESS',
                   rows_loaded=%s
                   WHERE run_id= %s
                   """,(no_of_rows_loaded,run_id))
    conn.commit()