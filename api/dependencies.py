from fastapi import Depends
from ..service.seller import Seller_service
from ..Database.session import sessiondep
from ..service.shipment import Shipment_service
from typing import Annotated

def get_shipment_service(session:sessiondep): 
    return Shipment_service(session)

shipmentservicedep = Annotated[Shipment_service, 
            Depends(get_shipment_service)]

def get_seller_service(session:sessiondep):
    return Seller_service(session)

sellerservicedep = Annotated[Seller_service,Depends(get_seller_service)]