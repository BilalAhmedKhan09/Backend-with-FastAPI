from typing import Any
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel,Field
from .models import ShipmentCreate, ShipmentRead, ShipmentUpdate

app = FastAPI()

shipments = {
    12701: {"weight": 8.2, "content": "aluminum sheets", "status": "placed", "destination": 11002},
    12702: {"weight": 14.7, "content": "steel rods", "status": "shipped", "destination": 11003},
    12703: {"weight": 11.4, "content": "copper wires", "status": "delivered", "destination": 11002},
    12704: {"weight": 17.8, "content": "iron plates", "status": "in transit", "destination": 11005},
    12705: {"weight": 10.3, "content": "brass fittings", "status": "returned", "destination": 11008},
}

@app.get("/shipment", response_model = ShipmentRead)
def get_id(id:int):
    if id not in shipments:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = "id does not exist")
    return shipments[id]
    

@app.post("/shipment", response_model=None)
def add_shipment(shipment : ShipmentCreate) -> ShipmentCreate:
    new_id = max(shipments.keys()) + 1
    shipments[new_id] = {
        **shipment.model_dump(),
        "status": "placed",
    }
    return shipments[new_id]

@app.patch("/shipment", response_model=ShipmentRead)
def update_shipment(id: int, body: ShipmentUpdate):
    shipments[id].update(body.model_dump(exclude_none = True))
    return shipments[id]


@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    shipments.pop(id)
    return {"detail": f"Shipment with id #{id} is deleted!"}