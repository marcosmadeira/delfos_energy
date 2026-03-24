# dagster_pipeline/jobs.py
from dagster import job
from .assets import raw_data, transformed_data, loaded_data

@job
def etl_job():
    ld = loaded_data(transformed_data(raw_data()))