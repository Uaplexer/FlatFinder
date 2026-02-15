from typing import Annotated, Type
from collections import defaultdict

from arq import ArqRedis
from fastapi import Depends

from src.core.config import settings
from src.infrastructure.redis.di import Redis
from src.application.listing.handlers.new_listings_found import NewListingsFoundHandler
from src.domain.listing.events import NewListingsFoundEvent
from src.application.request.handlers.request_finished import RequestCycleFinishedHandler
from src.application.request.handlers.request_created import RequestCreatedHandler
from src.application.request_source.handlers.request_source_failed import RequestSourceFailedHandler
from src.application.request_source.handlers.request_source_started import RequestSourceStartedHandler
from src.application.request_source.handlers.request_source_finished import RequestSourceFinishedHandler
from src.domain.request.events import RequestCreatedEvent, RequestSourceStartedEvent, RequestSourceFinishedEvent, \
    RequestSourceFailedEvent, RequestFinishedEvent
from src.application.request.state import RequestStateManager, RequestStateMan
from src.application.request_source.state import RequestSourceStateManager, RequestSourceStateMan
from src.application.unit_of_work.uow import UnitOfWork, UOW

from src.application.common.events.event_handler import EventHandler
from src.domain.common.event import DomainEvent
from src.domain.common.event_bus import DomainEventBus


class InMemoryEventBus(DomainEventBus):
    def __init__(self):
        self._handlers: dict[type[DomainEvent], list[EventHandler]] = defaultdict(list)

    def register(self, event_type: Type[DomainEvent], handler: EventHandler):
        self._handlers[event_type].append(handler)

    async def publish(self, event: DomainEvent):
        handlers = self._handlers[type(event)]

        for handler in handlers:
            await handler.handle(event)


def build_event_bus(
        uow: UnitOfWork,
        redis: ArqRedis,
        request_state_manager: RequestStateManager,
        request_source_state: RequestSourceStateManager,
) -> InMemoryEventBus:
    bus = InMemoryEventBus()

    bus.register(
        RequestCreatedEvent,
        RequestCreatedHandler(request_state_manager, request_source_state)
    )

    bus.register(
        RequestSourceStartedEvent,
        RequestSourceStartedHandler(request_source_state)
    )

    bus.register(
        RequestSourceFinishedEvent,
        RequestSourceFinishedHandler(request_state_manager, request_source_state)
    )

    bus.register(
        RequestSourceFailedEvent,
        RequestSourceFailedHandler(request_source_state)
    )

    bus.register(
        RequestFinishedEvent,
        RequestCycleFinishedHandler(uow, request_state_manager)
    )

    bus.register(NewListingsFoundEvent, NewListingsFoundHandler(redis, settings.telegram))

    return bus


def get_event_bus(
        uow: UOW,
        redis: Redis,
        request_state_manager: RequestStateMan,
        request_source_state_manager: RequestSourceStateMan
) -> InMemoryEventBus:
    return build_event_bus(uow, redis, request_state_manager, request_source_state_manager)


EventBus = Annotated[InMemoryEventBus, Depends(get_event_bus)]
