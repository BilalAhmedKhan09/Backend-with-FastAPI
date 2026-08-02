from pathlib import Path
from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlmodel import SQLModel
from sqlalchemy.orm import sessionmaker
from ..config import settings


engine = create_async_engine( url = settings.POSTGRES_URL)

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

async def create_session():
    async_session = sessionmaker(
        bind = engine,
        class_ = AsyncSession,
        expire_on_commit = False
    )
    async with async_session() as session:
        yield session

sessiondep = Annotated[AsyncSession,Depends(create_session)]