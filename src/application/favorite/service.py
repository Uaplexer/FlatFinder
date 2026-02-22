from typing import Annotated

from fastapi import Depends

from src.infrastructure.db.orm import Favorite
from src.infrastructure.db.uow import UnitOfWork, UOW


class FavoriteService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def toggle(self, listing_id: int):
        async with self.uow:
            listing = await self.uow.listings.get(listing_id)
            if not listing:
                return False

            existing = await self.uow.favorites.get_by_listing_id(listing_id)

            if existing:
                await self.uow.favorites.delete(existing)
                return False

            favorite = Favorite(listing_id=listing_id)
            self.uow.favorites.add(favorite)

            return True

    async def get_all(self):
        async with self.uow:
            return await self.uow.favorites.get_all()


def get_favorite_service(uow: UOW):
    return FavoriteService(uow)


FavoriteServ = Annotated[FavoriteService, Depends(get_favorite_service)]
