from abc import ABC, abstractmethod

from src.domain.common.event import DomainEvent


class DomainEventBus(ABC):

    @abstractmethod
    async def publish(self, event: DomainEvent) -> None:
        ...

    @abstractmethod
    def register(self, event_type: type[DomainEvent], handler):
        ...
