from fastapi import APIRouter

from src.application.listing.repository import ListingRepo
from src.application.listing.schemas import GetListingOrderQueryRequest
from src.base_schemas import Pagination

router = APIRouter()


@router.get('')
async def get_listings_paginated(listing_repository: ListingRepo,
                                 pagination: Pagination,
                                 order: GetListingOrderQueryRequest):
    return await listing_repository.get_paginated_ordered(pagination.page,
                                                          pagination.per_page,
                                                          order.sort_by,
                                                          order.order_direction)


@router.delete('')
async def delete_all_listings(listing_repository: ListingRepo):
    await listing_repository.delete_all()
    return {"message": "Listings deleted"}
