from datetime import datetime, timedelta
from ..Database.schemas import Shipment
from ..api.routers.models import ShipmentCreate, ShipmentRead, ShipmentStatus, ShipmentUpdate
from sqlalchemy.ext.asyncio import AsyncSession

class Shipment_service:
    def __init__(self,session:AsyncSession):
        self.session = session

    async def get(self,id:int) -> Shipment | None:
        return await self.session.get(Shipment,id)

    async def add(self,shipment:ShipmentCreate) -> Shipment:
        new_shipment = Shipment(
            **shipment.model_dump(),
            status=ShipmentStatus.placed,
            estimated_delivery=datetime.now()+ timedelta(days=3))
        self.session.add(new_shipment)
        await self.session.commit()
        await self.session.refresh(new_shipment)
        return new_shipment

    async def update(self,id,shipment:ShipmentUpdate) -> ShipmentRead | None:
        existing = await self.session.get(Shipment,id)
        if existing is None:
            return None
        update = shipment.model_dump(exclude_none=True)
        existing.sqlmodel_update(update)
        self.session.add(existing)
        await self.session.commit()
        await self.session.refresh(existing)
        return existing

    async def delete(self,id:int) -> dict[str, str]:
        existing = await self.session.get(Shipment, id)
        if existing is None:
            return {"detail": f"Shipment with id:{id} does not exist!"}
        await self.session.delete(existing)
        await self.session.commit()
        return {"detail": f"Shipment with id:{id} is deleted!"}
