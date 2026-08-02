from typing import Any
from fastapi import FastAPI, HTTPException, status
<<<<<<< Updated upstream
from pydantic import BaseModel,Field
from .models import ShipmentCreate, ShipmentRead, ShipmentUpdate
from .database import Database
app = FastAPI()

db = Database()

@app.get("/shipment", response_model = ShipmentRead)
def get_id(id:int):
    result = db.get_shipment(id)
    if result is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = "id does not exist")
    return result
    
@app.post("/shipment", response_model=None)
def add_shipment(shipment : ShipmentCreate) -> dict[str,Any]:
    id = db.new_shipment(shipment)
    return {"id":id}

@app.patch("/shipment", response_model=ShipmentRead)
def update_shipment(id: int, shipment: ShipmentUpdate):
    result = db.update_shipment(id, shipment)
    return result


@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    check = db.delete_shipment(id)
    if check == -1: 
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            details="No such item exists")
    else:
        return {"detail": f"Shipment with id:{id} is deleted!"}
=======
from .Database.schemas import Shipment
from .Database.session import sessiondep, create_tables
from .models import ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentUpdate
from .api.router import router


@asynccontextmanager
async def handler(app:FastAPI):
    print("Server Started...")
    await create_tables()
    yield

app = FastAPI(lifespan = handler)
app.include_router(router)

>>>>>>> Stashed changes
