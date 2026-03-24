# api/db.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@source_db:5432/source_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)