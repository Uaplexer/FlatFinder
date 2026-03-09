from fastapi import APIRouter

from src.application.favorite.service import FavoriteServ
from src.infrastructure.db.repositories.listing import ListingRepo
from src.application.listing.schemas import GetListingOrderQueryRequest
from src.domain.common.base_schemas import Pagination

router = APIRouter()


@router.get('')
async def get_listings_paginated(listing_repository: ListingRepo,
                                 pagination: Pagination,
                                 order: GetListingOrderQueryRequest):
    return await listing_repository.get_paginated_ordered(
        pagination.page,
        pagination.per_page,
        order.sort_by,
        order.order_direction,)


@router.get('/favorites')
async def get_all_favorite_listings(listing_repository: ListingRepo):
    return await listing_repository.get_all_favorite()


@router.post('/{listing_id}/favorite')
async def toggle(listing_id: int, service: FavoriteServ):
    return await service.toggle(listing_id)


@router.delete('')
async def delete_all_listings(listing_repository: ListingRepo):
    await listing_repository.delete_all()
    return {"message": "Listings deleted"}
