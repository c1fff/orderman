from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from fastapi import APIRouter
from src.config import settings

router = APIRouter()
engine = create_async_engine(
    settings.DATABASE_URL_asyncpg,
    echo=True
)


new_session = async_sessionmaker(engine, expire_on_commit=False)
AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
class Base(DeclarativeBase):
    pass
