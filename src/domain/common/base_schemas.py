from dataclasses import dataclass
from typing import Optional, Annotated

from fastapi import Query, Depends

from src.domain.common.base_enums import OrderDirection


@dataclass
class PaginationQuery:
    per_page: Optional[int] = Query(30, ge=1, le=30)
    page: Optional[int] = Query(1, ge=1)


Pagination = Annotated[PaginationQuery, Depends()]


@dataclass
class OrderDirectionQuery:
    order_direction: OrderDirection = Query(OrderDirection.desc)
