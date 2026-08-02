from contextlib import asynccontextmanager
from datetime import datetime, timedelta
from typing import Any
from fastapi import Depends, FastAPI, HTTPException, status
from .Database.schemas import Shipment
from .Database.session import sessiondep, create_tables
from .models import ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentUpdate

@asynccontextmanager
async def handler(app:FastAPI):
    print("Server Started...")
    create_tables()
    yield

app = FastAPI(lifespan = handler)

@app.get("/shipment", response_model = ShipmentRead)
def get_shipments(id:int, session:sessiondep):
    result = session.get(Shipment,id)
    if result is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = "id does not exist")
    return result
    
@app.post("/shipment", response_model=None)
def add_shipment(shipment : ShipmentCreate,session:sessiondep) -> dict[str,Any]:
    new_shipment = Shipment(**shipment.model_dump(),
                            status=ShipmentStatus.placed,
                            estimated_delivery=datetime.now()+ timedelta(days=3))
    session.add(new_shipment)
    session.commit()
    session.refresh(new_shipment)
    return {"id":new_shipment.id}

@app.patch("/shipment", response_model=ShipmentRead)
def update_shipment(id: int, shipment: ShipmentUpdate,session:sessiondep):
    update = shipment.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Nothing updated")
    existing = session.get(Shipment,id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="id does not exist")
    existing.sqlmodel_update(update)
    session.add(existing)
    session.commit()
    session.refresh(existing)
    return existing


@app.delete("/shipment")
def delete_shipment(id: int,session:sessiondep) -> dict[str, str]:
    session.delete(session.get(Shipment, id))
    return {"detail": f"Shipment with id:{id} is deleted!"}