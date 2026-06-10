"""
app/database/base.py

SQLAlchemy DeclarativeBase — all ORM models inherit from this.
Import this module in alembic/env.py so Alembic can discover all models.
"""
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
