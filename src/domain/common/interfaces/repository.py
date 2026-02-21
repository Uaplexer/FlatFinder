from abc import ABC, abstractmethod
from typing import Sequence, Any

from src.infrastructure.db.orm import Listing, Favorite, Request, RequestSource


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


class IFavoriteRepository(ABC):
    @abstractmethod
    async def get_by_listing_id(self, listing_id: int) -> Favorite | None:
        ...

    @abstractmethod
    async def get_all(self) -> Sequence[Favorite]:
        ...

    @abstractmethod
    def add(self, favorite: Favorite) -> None:
        ...

    @abstractmethod
    async def delete(self, favorite: Favorite) -> None:
        ...


class IRequestRepository(ABC):
    @abstractmethod
    async def get_by_id(self, _id: int) -> Request | None:
        ...

    @abstractmethod
    async def get_all(self) -> Sequence[Request]:
        ...

    @abstractmethod
    async def get_all_with_sources(self) -> Sequence[Request]:
        ...

    @abstractmethod
    async def get_source_by_id(self, _id: int) -> RequestSource | None:
        ...

    @abstractmethod
    async def get_source_with_request(self, request_source_id: int) -> RequestSource | None:
        ...

    @abstractmethod
    async def get_sources(self, request_id: int) -> Sequence[RequestSource]:
        ...

    @abstractmethod
    async def create(self, request: Request) -> Request:
        ...

    @abstractmethod
    async def update_fields(self, _id: int, values: dict) -> Request | None:
        ...

    @abstractmethod
    async def create_sources(self, sources: list[RequestSource]) -> list[RequestSource]:
        ...
