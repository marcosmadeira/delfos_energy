# target_db/init_db.py
from sqlalchemy import create_engine
from .models import Base, Signal
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@target_db:5432/target_db"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)

    session = Session()

    signals = [
        "wind_speed_mean",
        "wind_speed_min",
        "wind_speed_max",
        "wind_speed_std",
        "power_mean",
        "power_min",
        "power_max",
        "power_std",
    ]

    for s in signals:
        if not session.query(Signal).filter_by(name=s).first():
            session.add(Signal(name=s))

    session.commit()
    session.close()


if __name__ == "__main__":
    init_db()