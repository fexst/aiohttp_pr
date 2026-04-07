import datetime
import os

from sqlalchemy import DateTime, String, Integer, func
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, MappedColumn, mapped_column
from dotenv import load_dotenv
load_dotenv()

POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "secret")
POSTGRES_USER = os.getenv("POSTGRES_USER", "app")
POSTGRES_DB = os.getenv("POSTGRES_DB", "app")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5431")

POSTGRES_DSN = (
    f"postgresql+asyncpg://"
    f"{POSTGRES_USER}:{POSTGRES_PASSWORD}@"
    f"{POSTGRES_HOST}:{POSTGRES_PORT}/"
    f"{POSTGRES_DB}"
)

engine = create_async_engine(POSTGRES_DSN)
Session = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase, AsyncAttrs):

    @property
    def id_dict(self):
        return {"ad_id": self.ad_id}


class Ads(Base):

    __tablename__ = "ads"
    ad_id: MappedColumn[int] = mapped_column(Integer, primary_key=True)
    heading: MappedColumn[str] = mapped_column(String)
    describe: MappedColumn[str] = mapped_column(String)
    date_creation: MappedColumn[datetime.datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    owner: MappedColumn[str] = mapped_column(String)

    @property
    def dict(self):
        return {
            "ad_id": self.ad_id,
            "heading": self.heading,
            "describe": self.describe,
            "date_creation": int(self.date_creation.timestamp()),
            "owner":self.owner
        }


async def init_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_orm():
    await engine.dispose()
