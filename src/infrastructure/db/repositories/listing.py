from typing import Annotated, Sequence

from fastapi import Depends
from sqlalchemy import select, tuple_, desc, asc, text
from sqlalchemy.orm import joinedload

from src.core.utils import paginate_async
from src.infrastructure.db.orm import Favorite
from src.application.common.pagination_base import PaginationBase
from src.application.listing.enums import ListingOrderType
from src.domain.common.base_enums import OrderDirection
from src.infrastructure.db.di import DbSession
from src.infrastructure.db.repositories.base import BaseRepository
from src.infrastructure.db.orm import Listing
from src.domain.common.interfaces.repositories.listing import IListingRepository


class ListingRepository(BaseRepository[Listing], IListingRepository):
    model = Listing

    ORDER_MAPPING = {
        ListingOrderType.DateCreated: model.created_at,
        ListingOrderType.Price: model.price,
        ListingOrderType.RoomCount: model.rooms,
        ListingOrderType.LivingSpace: model.living_space_m2
    }

    async def get(self, _id: int):
        return await self.db.get_one(self.model, _id)

    async def get_all_favorite(self):
        query = (
            select(Favorite)
            .options(joinedload(Favorite.listing).joinedload(Listing.images))
        )

        result = await self.db.execute(query)

        favorites = result.scalars().unique().all()

        res = []

        for favorite in favorites:
            favorite.listing.is_favorite = True
            res.append(favorite.listing)

        return res

    async def get_paginated_ordered(self,
                                    page: int | None,
                                    per_page: int | None,
                                    order_by: ListingOrderType,
                                    order_direction: OrderDirection
                                    ) -> PaginationBase:

        favorite_exists = (
            select(self.model.id)
            .where(Favorite.listing_id == self.model.id)
            .exists()
        )

        query = select(self.model, favorite_exists.label("is_favorite")).options(joinedload(self.model.images))

        order_func = desc if order_direction.value == OrderDirection.desc else asc

        query = query.order_by(order_func(self._map_order_type(order_by)))

        result, count, total_pages = await paginate_async(self.db, query, page, per_page)

        items = [
            {
                **listing.__dict__,
                "is_favorite": is_favorite
            }
            for listing, is_favorite in result
        ]

        return PaginationBase(items=items, page=page, page_size=per_page, total_pages=total_pages, total=count)

    async def add_all(self, models: Sequence[Listing]) -> list[Listing]:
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
