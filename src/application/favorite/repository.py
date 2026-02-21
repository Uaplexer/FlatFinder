from typing import Annotated

from fastapi import Depends

from src.domain.common.base_repository import BaseRepository
from src.infrastructure.db.di import DbSession

from src.infrastructure.db.orm import Favorite


class FavoriteRepository(BaseRepository[Favorite]):
    model = Favorite

    async def get_by_listing_id(self, listing_id: int) -> Favorite | None:
        return await self.db.scalar(
            self._select().where(Favorite.listing_id == listing_id)
        )

    async def get_all(self):
        return (await self.db.scalars(self._select())).all()

    def add(self, favorite: Favorite):
        self.db.add(favorite)

    async def delete(self, favorite: Favorite):
        await self.db.delete(favorite)


def get_favorite_repository(session: DbSession):
    return FavoriteRepository(session)


FavoriteRepo = Annotated[FavoriteRepository, Depends(get_favorite_repository)]
