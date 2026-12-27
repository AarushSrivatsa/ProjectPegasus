from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

from config import DATABASE_URL


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)


# All ORM models will inherit from this Base.
class Base(DeclarativeBase):
    pass
