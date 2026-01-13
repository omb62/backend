from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# -------------------------------------------------------------------
# SQLAlchemy Base
# -------------------------------------------------------------------

Base = declarative_base()

# -------------------------------------------------------------------
# Database Engine
# -------------------------------------------------------------------

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,
    future=True,
)

# -------------------------------------------------------------------
# Session Factory
# -------------------------------------------------------------------

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# -------------------------------------------------------------------
# Dependency
# -------------------------------------------------------------------

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
