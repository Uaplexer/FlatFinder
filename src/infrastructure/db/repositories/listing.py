from typing import Annotated, Sequence

from fastapi import Depends
from sqlalchemy import select, tuple_, desc, asc, text
from sqlalchemy.orm import joinedload

from src.application.common.pagination_base import PaginationBase
from src.application.listing.enums import ListingOrderType
from src.domain.common.base_enums import OrderDirection
from src.infrastructure.db.di import DbSession
from src.infrastructure.db.repositories.base import BaseRepository
from src.infrastructure.db.orm import Listing
from domain.common.interfaces.repositories.listing import IListingRepository


class ListingRepository(BaseRepository[Listing], IListingRepository):
    model = Listing

    ORDER_MAPPING = {
        ListingOrderType.DateCreated: model.created_at,
        ListingOrderType.Price: model.price,
        ListingOrderType.RoomCount: model.rooms,
        ListingOrderType.LivingSpace: model.living_space_m2
    }

    async def get_by_id(self, _id: int):
        return await self.db.get_one(self._select(), _id)

    async def get_paginated_ordered(self,
                                    page: int | None,
                                    per_page: int | None,
                                    order_by: ListingOrderType,
                                    order_direction: OrderDirection
                                    ) -> PaginationBase[Listing]:

        query = self._select().options(joinedload(self.model.images), joinedload(self.model.location))

        order_func = desc if order_direction.value == OrderDirection.desc else asc

        query = query.order_by(order_func(self._map_order_type(order_by)))

        return await PaginationBase.paginate_async(self.db,
                                                   query,
                                                   page,
                                                   per_page)

    async def create_multiple(self, models: Sequence[Listing]) -> list[Listing]:
        unique = {}
        for m in models:
            key = (m.external_id, m.portal)
            unique[key] = m

        stmt = select(Listing.external_id, Listing.portal).where(
            tuple_(Listing.external_id, Listing.portal).in_(list(unique.keys()))
        )

        result = await self.db.execute(stmt)
        existing = set(result.all())

        new_models = [
            m for m in list(unique.values())
            if (m.external_id, m.portal) not in existing
        ]

        if new_models:
            self.db.add_all(new_models)
            await self.db.commit()

        return new_models

    async def delete_all(self):
        await self.db.execute(text("TRUNCATE TABLE listings CASCADE"))
        await self.db.commit()

    def _map_order_type(self, order_by: ListingOrderType):
        return self.ORDER_MAPPING[order_by]


def get_listing_repository(db: DbSession) -> ListingRepository:
    return ListingRepository(db)


ListingRepo = Annotated[ListingRepository, Depends(get_listing_repository)]
