# from dagster import asset
# import pandas as pd
# import httpx
# from dagster import AssetIn, asset
# # ----------------------
# # EXTRACT
# # ----------------------
# @asset
# def raw_data():
#     response = httpx.get(
#         "http://api:8000/data",
#         params={
#             "start": "2024-01-05",
#             "end": "2024-01-06",
#             "variables": ["wind_speed", "power"],
#         },
#     )

#     data = response.json()

#     if not data:
#         raise ValueError("Nenhum dado retornado da API")

#     return pd.DataFrame(data)


# # ----------------------
# # TRANSFORM
# # ----------------------
# @asset
# def transformed_data(raw_data: pd.DataFrame):
#     df = raw_data.copy()

#     df["timestamp"] = pd.to_datetime(df["timestamp"])
#     df = df.set_index("timestamp")

#     agg = df.resample("10min").agg({
#         "wind_speed": ["mean", "min", "max", "std"],
#         "power": ["mean", "min", "max", "std"],
#     })

#     agg.columns = ["_".join(col) for col in agg.columns]

#     return agg.reset_index()


# # ----------------------
# # LOAD
# # ----------------------

# @asset(
#     ins={"transformed_data": AssetIn()},
#     required_resource_keys={"target_db"}  # indica que usamos o recurso target_db
# )
# def loaded_data(context, transformed_data: pd.DataFrame):
#     # Acessando o recurso
#     engine = context.resources.target_db

#     transformed_data.to_sql(
#         "aggregated_data",
#         engine,
#         if_exists="replace",
#         index=False
#     )

#     return "Dados carregados com sucesso"



# dagster_pipeline/assets.py
from dagster import asset, DailyPartitionsDefinition
from etl.extract import extract
from etl.transform import transform
from etl.load import load

daily_partitions = DailyPartitionsDefinition(start_date="2024-01-01")

@asset(partitions_def=daily_partitions, key_prefix="etl_assets")
def raw_data(*, ctx):
    date = ctx.asset_partition_key_for_output()
    return extract(date)

@asset(partitions_def=daily_partitions, key_prefix="etl_assets")
def transformed_data(raw_data, *, ctx):
    return transform(raw_data)

@asset(partitions_def=daily_partitions, key_prefix="etl_assets")
def loaded_data(transformed_data, *, ctx):
    load(transformed_data)
    return transformed_data