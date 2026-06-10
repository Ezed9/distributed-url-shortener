"""
app/database/session.py

Async SQLAlchemy engine and session factory.

Usage in routes/services — inject via FastAPI Dependency:
    async def get_db() -> AsyncGenerator[AsyncSession, None]:
        async with SessionLocal() as session:
            yield session
"""
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings

engine = create_async_engine(
    settings.database_url,
    echo=settings.app_env == "development",  # Log SQL only in dev
    pool_pre_ping=True,                       # Reconnect on stale connections
)

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncSession:
    """FastAPI dependency — yields a DB session, closes on request end."""
    async with SessionLocal() as session:
        yield session
