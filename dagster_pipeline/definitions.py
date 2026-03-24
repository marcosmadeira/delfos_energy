from dagster import Definitions
from .assets import raw_data, transformed_data, loaded_data
from .resources import source_db, target_db

defs = Definitions(
    assets=[raw_data, transformed_data, loaded_data],
    resources={
        "source_db": source_db,
        "target_db": target_db,
    },
)