from fastapi import APIRouter
from .models import SellerCreate
from ..dependencies import sellerservicedep

router = APIRouter(prefix="/seller",tags=["Seller"])

@router.post("/signup")
async def create_seller(seller:SellerCreate, service:sellerservicedep)->dict[str,int]:
    return await service.create(seller)