# etl/transform.py
import pandas as pd

def transform(data):
    if not data:
        raise ValueError("Nenhum dado retornado da API")

    df = pd.DataFrame(data)

    if "timestamp" not in df.columns:
        raise ValueError(f"Colunas inválidas: {df.columns}")

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.set_index("timestamp")

    agg = df.resample("6min").agg({
        "wind_speed": ["mean", "min", "max", "std"],
        "power": ["mean", "min", "max", "std"]
    })

    agg.columns = ["_".join(col) for col in agg.columns]

    return agg.reset_index()