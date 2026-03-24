import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import os

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@source_db:5432/source_db"

engine = create_engine(DATABASE_URL)

date_range = pd.date_range("2024-01-01", periods=14400, freq="1min")

df = pd.DataFrame({
    "timestamp": date_range,
    "wind_speed": np.random.uniform(0, 20, len(date_range)),
    "power": np.random.uniform(0, 1000, len(date_range)),
    "ambient_temperature": np.random.uniform(10, 35, len(date_range)),
})

df.to_sql("data", engine, if_exists="replace", index=False)

print("Seed concluído com sucesso!")