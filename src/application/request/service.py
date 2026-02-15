from datetime import datetime, timezone, timedelta
from typing import Annotated, Sequence

from fastapi import Depends

from src.domain.listing.events import NewListingsFoundEvent
from src.application.common.events.in_memory_event_bus import InMemoryEventBus, EventBus
from src.domain.request.events import RequestCreatedEvent, RequestSourceStartedEvent, RequestSourceFailedEvent, \
    RequestSourceFinishedEvent, RequestFinishedEvent
from src.core.log import get_logger
from src.core.config import CrawlConfig, settings
from src.application.unit_of_work.uow import UnitOfWork, UOW
from src.application.request.enums import RequestStatus
from src.infrastructure.db.orm import Request, RequestSource

logger = get_logger(__name__)


class RequestService:
    def __init__(self,
                 uow: UnitOfWork,
                 event_bus: InMemoryEventBus,
                 crawl_config: CrawlConfig):

        self.uow = uow
        self.event_bus = event_bus
        self.crawl_config = crawl_config

    async def get_all(self):
        async with self.uow:
            return await self.uow.requests.get_all_with_sources()

    async def get_by_id(self, request_id: int):
        async with self.uow:
            return await self.uow.requests.get_by_id(request_id)

    async def get_sources(self, request_id: int) -> Sequence[RequestSource]:
        async with self.uow:
            return await self.uow.requests.get_sources(request_id)

    async def create_request(self, query: dict, interval_minutes: int):
        logger.info("Creating request", extra={"query": query, "interval": interval_minutes})
        async with self.uow:
            request = Request(
                query=query,
                status=RequestStatus.running,
                interval_minutes=interval_minutes,
                next_cycle=datetime.now(timezone.utc) + timedelta(minutes=interval_minutes)
            )
            await self.uow.requests.create(request)

            sources = [
                RequestSource(request_id=request.id, crawler_name=crawler.NAME)
                for crawler in self.crawl_config.crawlers
            ]

            await self.uow.requests.create_sources(sources)
            await self.uow.commit()

        await self.event_bus.publish(RequestCreatedEvent(request, sources))

        return request

    async def finish_request(self, request_id: int, interval_minutes: int):
        await self.event_bus.publish(RequestFinishedEvent(request_id, interval_minutes))

    async def process_request_source(self, source_id: int):
        logger.info("Processing request source", extra={"request_source_id": source_id})
        new_listings_count = 0

        async with self.uow:
            source = await self.uow.requests.get_source_with_request(source_id)
            if not source:
                logger.warning("Request source not found", extra={"request_source_id": source_id})
                return

            crawler_class = self.crawl_config.crawlers_map[source.crawler_name]

            await self.event_bus.publish(RequestSourceStartedEvent(source.id))
            try:
                listings = await crawler_class().get_results(source.request.query)

                new_listings = await self.uow.listings.create_multiple(listings)

                new_listings_count = len(new_listings)

                if new_listings_count > 0:
                    await self.event_bus.publish(NewListingsFoundEvent(new_listings))

                await self.uow.commit()

            except Exception as error:
                await self.event_bus.publish(RequestSourceFailedEvent(source.id, source.crawler_name, str(error)))
                raise error

        await self.event_bus.publish(RequestSourceFinishedEvent(source.id, source.request.id, new_listings_count))


async def get_request_service(uow: UOW, event_bus: EventBus):
    return RequestService(uow, event_bus, settings.crawler)


RequestServ = Annotated[RequestService, Depends(get_request_service)]
