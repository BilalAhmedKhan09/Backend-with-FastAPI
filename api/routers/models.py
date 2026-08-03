from datetime import datetime
from enum import Enum
from pydantic import BaseModel, EmailStr, Field

class ShipmentStatus(str, Enum):
    placed = "placed"
    in_transit = "in_transit"
    out_for_delivery = "out_for_delivery"
    delivered = "delivered"

class BaseShipment(BaseModel):
    content: str
    weight: float = Field(le=25)
    destination: int

class ShipmentCreate(BaseShipment):
    pass

class ShipmentRead(BaseShipment):
    id: int
    status: ShipmentStatus
    estimated_delivery: datetime

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus | None = None
    estimated_delivery: datetime | None = None

class BaseSeller(BaseModel):
    name:str
    email:EmailStr

class SellerCreate(BaseSeller):
    password:str = Field(min_length=8, max_length=72)
    