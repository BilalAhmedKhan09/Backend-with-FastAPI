import bcrypt
from ..Database.schemas import Sellers
from ..api.routers.models import SellerCreate
from sqlalchemy.ext.asyncio import AsyncSession


class Seller_service:
    def __init__(self,session:AsyncSession):
        self.session = session

    async def create(self,seller:SellerCreate)-> dict[str,int]:
        new_seller = Sellers(**seller.model_dump(exclude=["password"]))
        hashedpwd = bcrypt.hashpw(seller.password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        new_seller.password_hash = hashedpwd
        self.session.add(new_seller)
        await self.session.commit()
        await self.session.refresh(new_seller)
        return {"id": new_seller.id}
    
