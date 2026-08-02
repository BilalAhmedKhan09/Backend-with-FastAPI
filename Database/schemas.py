from datetime import datetime
from sqlmodel import Field, SQLModel
from ..models import ShipmentStatus


class Shipment(SQLModel, table=True):
    __tablename__ = "shipments"
    id:int | None = Field(primary_key =True, default= None)
    content: str
    weight : float = Field(le = 25)
    status : ShipmentStatus
    destination : int
    estimated_delivery : datetime
