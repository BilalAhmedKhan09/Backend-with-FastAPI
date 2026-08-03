from fastapi import APIRouter
from ..routers.shipment import router as shipment
from ..routers.seller import router as seller


master_router = APIRouter()
master_router.include_router(shipment)
master_router.include_router(seller)