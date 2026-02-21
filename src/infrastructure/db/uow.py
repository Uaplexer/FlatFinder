from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.db.di import DbSession
from src.infrastructure.db.repositories.listing import ListingRepository
from src.infrastructure.db.repositories.request import RequestRepository
from src.infrastructure.db.repositories.favorite import FavoriteRepository
from src.domain.common.interfaces.uow import IUnitOfWork


class UnitOfWork(IUnitOfWork):
    def __init__(self, session: AsyncSession):
        self.session = session
        self._repos: dict = {}

    async def __aenter__(self):
        await self.session.begin()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.session.rollback()
        else:
            await self.session.commit()

    @property
    def requests(self) -> RequestRepository:
        if "requests" not in self._repos:
            self._repos["requests"] = RequestRepository(self.session)
        return self._repos["requests"]

    @property
    def listings(self) -> ListingRepository:
        if "listings" not in self._repos:
            self._repos["listings"] = ListingRepository(self.session)
        return self._repos["listings"]

    @property
    def favorites(self) -> FavoriteRepository:
        if "favorites" not in self._repos:
            self._repos['favorites'] = FavoriteRepository(self.session)
        return self._repos['favorites']


def get_uow(session: DbSession):
    return UnitOfWork(session)


UOW = Annotated[UnitOfWork, Depends(get_uow)]
