from typing import Annotated, Sequence

from fastapi import Depends
from sqlalchemy import select, text
from sqlalchemy.orm import joinedload

from src.infrastructure.db.di import DbSession
from src.infrastructure.db.repositories.base import BaseRepository
from src.infrastructure.db.orm import RequestSource, Request
from src.domain.common.interfaces.repositories.request import IRequestRepository


class RequestRepository(BaseRepository[Request], IRequestRepository):
    model = Request

    async def get(self, _id: int) -> Request | None:
        return await self.db.get(self.model, _id)

    async def get_all(self):
        result = await self.db.execute(self._select())
        return result.scalars().all()

    async def get_all_with_sources(self):
        stmt = select(Request).options(joinedload(Request.sources))
        return (await self.db.execute(stmt)).scalars().unique().all()

    async def get_source_by_id(self, _id: int) -> RequestSource | None:
        return await self.db.get(RequestSource, _id)

    async def get_source_with_request(self, request_source_id: int) -> RequestSource | None:
        return await self.db.scalar(
            select(RequestSource)
            .options(joinedload(RequestSource.request))
            .filter_by(id=request_source_id)
            .limit(1))

    async def get_sources(self, request_id: int) -> Sequence[RequestSource]:
        stmt = (select(RequestSource)
                .options(joinedload(RequestSource.request))
                .filter_by(request_id=request_id))
        return (await self.db.execute(stmt)).scalars().unique().all()

    async def add(self, request: Request) -> Request:
        self.db.add(request)

        await self.db.flush()

        return request

    async def delete_all(self):
        await self.db.execute(text("TRUNCATE TABLE requests CASCADE"))
        await self.db.commit()

    async def update_fields(self, _id: int, values: dict) -> Request | None:
        obj = await self.get(_id)
        if not obj:
            return None

        for field, value in values.items():
            setattr(obj, field, value)

        await self.db.flush()
        return obj

    async def add_sources(self, sources: list[RequestSource]):
        self.db.add_all(sources)

        return sources


def get_request_repository(db: DbSession) -> RequestRepository:
    return RequestRepository(db)


RequestRepo = Annotated[RequestRepository, Depends(get_request_repository)]
