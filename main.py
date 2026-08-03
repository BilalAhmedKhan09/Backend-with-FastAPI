from contextlib import asynccontextmanager
from fastapi import FastAPI
from .Database.session import create_tables
from .api.routers.router import master_router


@asynccontextmanager
async def handler(app:FastAPI):
    print("Server Started...")
    await create_tables()
    yield

app = FastAPI(lifespan = handler)
app.include_router(master_router)

