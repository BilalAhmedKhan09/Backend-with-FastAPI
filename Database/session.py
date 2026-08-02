from pathlib import Path
from typing import Annotated
from fastapi import Depends
from sqlalchemy import create_engine
from sqlmodel import Session
from .schemas import Shipment

DB_PATH = Path(__file__).resolve().parent.parent / "sqlite_db.db"
engine = create_engine( url = f"sqlite:///{DB_PATH}", 
              connect_args = {"check_same_thread": False},)

def create_tables():
    Shipment.metadata.create_all(bind = engine)

def create_session():
    with Session(bind=engine) as session:
        yield session 

sessiondep = Annotated[Session,Depends(create_session)]