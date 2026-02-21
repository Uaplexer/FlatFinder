from abc import ABC, abstractmethod

from src.domain.common.interfaces.repositories.request import IRequestRepository
from src.domain.common.interfaces.repositories.listing import IListingRepository
from src.domain.common.interfaces.repositories.favorite import IFavoriteRepository

class IUnitOfWork(ABC):

    @abstractmethod
    async def __aenter__(self) -> "IUnitOfWork":
        ...

    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        ...

    @property
    @abstractmethod
    def requests(self) -> IRequestRepository:
        ...

    @property
    @abstractmethod
    def listings(self) -> IListingRepository:
        ...

    @property
    @abstractmethod
    def favorites(self) -> IFavoriteRepository:
        ...
