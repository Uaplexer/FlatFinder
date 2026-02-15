from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from src.domain.common.event import DomainEvent

E = TypeVar("E", bound=DomainEvent)


class EventHandler(ABC, Generic[E]):

    @abstractmethod
    async def handle(self, event: E) -> None:
        ...
