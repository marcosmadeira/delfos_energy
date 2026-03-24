# etl/extract.py
import httpx
from time import sleep

def extract(date):
    url = "http://api:8000/data"
    
    for _ in range(10):
        try:
            response = httpx.get(
                url,
                params={
                    "start": date,
                    "end": date,
                    "variables": ["wind_speed", "power"]
                },
                timeout=300
            )
            return response.json()
        except Exception as e:
            print("API não pronta,   retry...")
            sleep(3)

    raise Exception("API não respondeu")