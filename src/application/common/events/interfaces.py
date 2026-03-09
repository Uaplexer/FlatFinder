from abc import ABC, abstractmethod


class EventHandler[Event](ABC):

    @abstractmethod
    async def handle(self, event: Event) -> None:
        ...
