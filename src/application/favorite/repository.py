from typing import Annotated

from fastapi import Depends

from src.base_repository import BaseRepository
from src.infrastructure.db.di import DbSession

from src.infrastructure.db.orm import Favorite


class FavoriteRepository(BaseRepository):
    model = Favorite

    async def get_all(self):
        return (await self.db.execute(self._select())).scalars().all()


def get_favorite_repository(session: DbSession):
    return FavoriteRepository(session)


FavoriteRepo = Annotated[FavoriteRepository, Depends(get_favorite_repository)]
