"""Prediction log. Given for Part 1; Part 2 adds one column.

SQLite by default, so no server is needed. Alembic creates the table.
"""

import os
from datetime import datetime
from pathlib import Path

from sqlalchemy import create_engine, func
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{Path(__file__).parent / 'predictions.db'}")

engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class PredictionRow(Base):
    __tablename__ = "predictions"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str]
    label: Mapped[str]
    model_version: Mapped[str]
    latency_ms: Mapped[float | None]  # nullable: rows from before this column have none
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


def get_db():
    with Session(engine) as db:
        yield db
