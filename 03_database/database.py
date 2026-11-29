import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Local Homebrew Postgres needs no password. Put any password in DATABASE_URL, not here.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://localhost/fastapi")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """One session per request, closed afterwards."""
    with SessionLocal() as db:
        yield db
