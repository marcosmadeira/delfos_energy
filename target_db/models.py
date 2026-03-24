# target_db/models.py

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Signal(Base):
    __tablename__ = "signal"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True)

    data = relationship("Data", back_populates="signal")


class Data(Base):
    __tablename__ = "data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, index=True)
    signal_id = Column(Integer, ForeignKey("signal.id"))
    value = Column(Float)

    signal = relationship("Signal", back_populates="data")