# # etl/load.py
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from target_db.models import Signal, Data
# import pandas as pd

# DATABASE_URL = "postgresql+psycopg2://postgres:postgres@target_db:5432/target_db"

# engine = create_engine(DATABASE_URL)
# Session = sessionmaker(bind=engine)


# def load(df: pd.DataFrame):
#     session = Session()

#     if session.query(Signal).count() == 0:
#         session.add_all([
#             Signal(name="wind_speed"),
#             Signal(name="power"),
#         ])
#         session.commit()

#     # mapear signals
#     signals = {s.name: s.id for s in session.query(Signal).all()}

#     df_melt = df.melt(id_vars=["timestamp"], var_name="signal", value_name="value")

#     df_melt["signal_id"] = df_melt["signal"].map(signals)

#     df_final = df_melt[["timestamp", "signal_id", "value"]]

#     df_final.to_sql("data", engine, if_exists="append", index=False)

#     session.close()


# etl/load.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from target_db.models import Signal, Data
import pandas as pd

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@target_db:5432/target_db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def load(df: pd.DataFrame):
    session = Session()

    # garantir que os signals existam
    signal_names = df.columns.drop("timestamp")
    for s in signal_names:
        if not session.query(Signal).filter_by(name=s).first():
            session.add(Signal(name=s))
    session.commit()

    signals = {s.name: s.id for s in session.query(Signal).all()}

    df_melt = df.melt(id_vars=["timestamp"], var_name="signal", value_name="value")
    df_melt["signal_id"] = df_melt["signal"].map(signals)
    df_final = df_melt[["timestamp", "signal_id", "value"]]

    df_final.to_sql("data", engine, if_exists="append", index=False)
    session.close()