from fastapi import APIRouter
from fastapi import HTTPException, status
from ..dependencies import shipmentservicedep
from ...Database.schemas import Shipment
from .models import ShipmentCreate, ShipmentUpdate

router = APIRouter(prefix="/shipment",tags=["Shipment"])

@router.get("", response_model = Shipment)
async def get_shipments(id:int, service:shipmentservicedep):
    result = await service.get(id)
    if result is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = "id does not exist")
    return result
    
@router.post("")
async def add_shipment(shipment : ShipmentCreate,service:shipmentservicedep) -> Shipment:
    return await service.add(shipment)

@router.patch("", response_model=Shipment)
async def update_shipment(id: int, shipment: ShipmentUpdate,service:shipmentservicedep):
    update = shipment.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Nothing updated")
    existing = await service.get(id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="id does not exist")
    return await service.update(id,shipment)


@router.delete("")
async def delete_shipment(id: int,service:shipmentservicedep) -> dict[str, str]:
    result = await service.delete(id)
    if result.get("detail","").endswith("does not exist!"):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=result["detail"])
    return result
