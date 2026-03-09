from abc import ABC, abstractmethod
from typing import Sequence

from src.infrastructure.db.orm import Favorite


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