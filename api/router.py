from fastapi import APIRouter
from fastapi import HTTPException, status
from .dependencies import servicedep
from ..Database.schemas import Shipment
from ..models import ShipmentCreate, ShipmentUpdate

router = APIRouter()

@router.get("/shipment", response_model = Shipment)
async def get_shipments(id:int, service:servicedep):
    result = await service.get(id)
    if result is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = "id does not exist")
    return result
    
@router.post("/shipment")
async def add_shipment(shipment : ShipmentCreate,service:servicedep) -> Shipment:
    return await service.add(shipment)

@router.patch("/shipment", response_model=Shipment)
async def update_shipment(id: int, shipment: ShipmentUpdate,service:servicedep):
    update = shipment.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Nothing updated")
    existing = await service.get(id)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="id does not exist")
    return await service.update(id,shipment)


@router.delete("/shipment")
async def delete_shipment(id: int,service:servicedep) -> dict[str, str]:
    result = await service.delete(id)
    if result.get("detail","").endswith("does not exist!"):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=result["detail"])
    return result
