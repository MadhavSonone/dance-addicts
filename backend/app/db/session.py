from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings

# Async database engine
engine = create_async_engine(

    # database URL from settings
    settings.DATABASE_URL,

    # echo SQL statements to the console if in development environment
    echo=settings.ENVIRONMENT == "development",

    # checks connection health before using it from the pool, preventing errors due to stale connections
    pool_pre_ping=True,
)

# Async session maker for creating database sessions
# Session Factory - creates new AsyncSession instances for interacting with the database
AsyncSessionLocal = async_sessionmaker(

    # bind the session maker to the async engine
    bind=engine,

    # use AsyncSession class for sessions
    class_=AsyncSession,

    # do not expire objects on commit, allowing access to them after the session is closed
    expire_on_commit=False,
)

# provides a session to the database 
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Get a database session."""

    # yield a new session from the session maker
    async with AsyncSessionLocal() as session:
        yield session