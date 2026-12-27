import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase


# Read the database URL from the environment.
# Falls back to a local SQLite database during development.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./pegasus.db")

# SQLite needs this option when used with FastAPI or other threaded applications.
connect_args = (
    {"check_same_thread": False}
    if DATABASE_URL.startswith("sqlite")
    else {}
)

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True,
)


# All ORM models will inherit from this Base.
class Base(DeclarativeBase):
    pass
