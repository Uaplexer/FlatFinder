from abc import ABC, abstractmethod
from typing import Sequence

from src.infrastructure.db.orm import Request, RequestSource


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
