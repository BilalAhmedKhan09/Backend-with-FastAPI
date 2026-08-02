from fastapi import Depends
from ..Database.session import sessiondep
from ..service.shipment import Shipment_service
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

def get_shipment_service(session:sessiondep): 
    return Shipment_service(session)

servicedep = Annotated[Shipment_service, 
            Depends(get_shipment_service)]