from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Query

from src.application.listing.enums import ListingOrderType, ListingEstateType, ListingDistributionType
from src.base_schemas import OrderDirectionQuery


@dataclass
class PostListingQuery:
    sort_by: ListingOrderType = Query(ListingOrderType.DateCreated)
    estate_types: list[ListingEstateType] = Query(ListingEstateType.Apartment)
    distribution_types: list[ListingDistributionType] = Query(ListingDistributionType.Rent)

    country_code: str = Query('de')

    state: str = Query()
    city: str = Query()

    price_min: float = Query(0, ge=0)
    price_max: float = Query(660, ge=0)

    living_area_m2_min: int = Query(1, ge=1)
    living_area_m2_max: int = Query(50, ge=1)


PostListingQueryRequest = Annotated[PostListingQuery, Depends()]


@dataclass
class OrderListingQuery(OrderDirectionQuery):
    sort_by: ListingOrderType = Query(ListingOrderType.DateCreated)


GetListingOrderQueryRequest = Annotated[OrderListingQuery, Depends()]
