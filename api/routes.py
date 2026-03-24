# api/routes.py

from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from typing import List, Union

from fastapi import HTTPException
from .db import SessionLocal
from .models import Data

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/data")
def get_data(
    start: str,
    end: str,
    variables: Union[List[str], str] = Query(...),
    db: Session = Depends(get_db)
):
    # 🔥 normalização
    if isinstance(variables, str):
        variables = variables.split(",")

    # 🔥 validação
    valid_columns = {"wind_speed", "power", "ambient_temperature"}

    for v in variables:
        if v not in valid_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid variable: {v}"
            )

    # 🔥 montar colunas dinamicamente
    columns = [getattr(Data, v) for v in variables]

    query = (
        db.query(Data.timestamp, *columns)
        .filter(Data.timestamp.between(start, end))
        .order_by(Data.timestamp)
    )

    results = query.all()

    return [
        {
            "timestamp": r[0],
            **{var: r[i+1] for i, var in enumerate(variables)}
        }
        for r in results
    ]