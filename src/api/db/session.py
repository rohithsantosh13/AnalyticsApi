import sqlmodel
from sqlmodel import SQLModel, Session
import timescaledb

from src.api.db.config import DATABASE_URL, DB_TIMEZONE

if DATABASE_URL == "":
    raise NotImplementedError("DATABASE_URL needs to be set")

engine = timescaledb.create_engine(DATABASE_URL, timezone=DB_TIMEZONE)


def init_db():
    print("creating database")
    SQLModel.metadata.create_all(engine)
    print("creating hypertables")
    timescaledb.metadata.create_all(engine)
    print("database initialized")


def get_session():
    with Session(engine) as session:
        yield session