from typing import Annotated

from fastapi import Depends

from src.infrastructure.db.orm import Favorite
from src.infrastructure.db.uow import UnitOfWork, UOW


class FavoriteService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def toggle(self, listing_id: int):
        async with self.uow as uow:
            listing = await uow.listings.get(listing_id)
            if not listing:
                return False

            existing = await uow.favorites.get_by_listing_id(listing_id)

            if existing:
                await uow.favorites.delete(existing)
                await uow.commit()
                return False

            favorite = Favorite(listing_id=listing_id)
            uow.favorites.add(favorite)
            await uow.commit()

            return True

    async def get_all(self):
        async with self.uow as uow:
            return await uow.favorites.get_all()


def get_favorite_service(uow: UOW):
    return FavoriteService(uow)


FavoriteServ = Annotated[FavoriteService, Depends(get_favorite_service)]
