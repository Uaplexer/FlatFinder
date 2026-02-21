from abc import ABC, abstractmethod
from typing import Sequence

from src.infrastructure.db.orm import Listing


class IListingRepository(ABC):
    @abstractmethod
    async def get_by_id(self, _id: int) -> Listing | None:
        ...

    @abstractmethod
    async def get_paginated_ordered(self, page: int | None, per_page: int | None, order_by: Any, order_direction: Any) -> Any:
        ...

    @abstractmethod
    async def create_multiple(self, models: Sequence[Listing]) -> list[Listing]:
        ...

    @abstractmethod
    async def delete_all(self) -> None:
        ...