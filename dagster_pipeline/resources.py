# dagster_pipeline/resources.py
from dagster import resource
from sqlalchemy import create_engine

@resource
def source_db():
    return create_engine("postgresql://postgres:postgres@source_db:5432/source_db")

@resource
def target_db():
    return create_engine("postgresql://postgres:postgres@target_db:5432/target_db")