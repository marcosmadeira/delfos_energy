# etl/main.py
from etl.extract import extract
from etl.transform import transform
from etl.load import load
import sys

def run_etl(date: str):
    data = extract(date)
    df = transform(data)
    load(df)

if __name__ == "__main__":
    date_arg = sys.argv[1] if len(sys.argv) > 1 else "2024-01-05"
    run_etl(date_arg)