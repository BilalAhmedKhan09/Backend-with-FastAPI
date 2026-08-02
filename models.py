from enum import Enum
from pydantic import BaseModel, Field


class ShipmentStatus(str, Enum):
    placed = "placed"
    in_transit = "in_transit"
    out_for_delivery = "out_for_delivery"
    delivered = "delivered"


class BaseShipment(BaseModel):
    content: str
    weight: float = Field(le=25)


<<<<<<< Updated upstream
class ShipmentRead(BaseShipment):
    status: ShipmentStatus


=======
>>>>>>> Stashed changes
class ShipmentCreate(BaseShipment):
    pass

class ShipmentRead(BaseShipment):
    id: int
    status: ShipmentStatus
    estimated_delivery: datetime

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus