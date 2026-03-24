# api/main.py

from fastapi import FastAPI
from .routes import router
from .models import Base
from .db import engine

app = FastAPI(title="Source Data API")

# cria tabelas automaticamente
# Base.metadata.create_all(bind=engine)

app.include_router(router)