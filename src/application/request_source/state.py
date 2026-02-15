from datetime import timezone, datetime
from typing import Annotated

from fastapi import Depends

from src.application.request.enums import RequestStatus
from src.infrastructure.redis.di import Redis
from src.infrastructure.redis.base_state_publisher import BaseStatePublisher


class RequestSourceStatePublisher(BaseStatePublisher):
    PREFIX = "request_source"
    CHANNEL = "request_source_events"


class RequestSourceStateManager:
    def __init__(self, publisher: RequestSourceStatePublisher):
        self.publisher = publisher

    async def init(self, source):
        await self.publisher.patch(source.id, {
            "id": source.id,
            "status": RequestStatus.pending.value,
            "crawler_name": source.crawler_name,
            "request_id": source.request_id
        })

    async def start(self, source_id: int):
        await self.publisher.patch(source_id, {
            "status": RequestStatus.running.value,
            "started_at": datetime.now(timezone.utc).isoformat()
        })

    async def fail(self, source_id: int, error: str):
        await self.publisher.patch(source_id, {
            "status": RequestStatus.failed.value,
            "error_message": error,
            "finished_at": datetime.now(timezone.utc).isoformat()
        })

    async def finish(self, source_id: int, found_new: int):
        await self.publisher.patch(source_id, {
            "status": RequestStatus.stopped.value,
            "found_new": found_new,
            "finished_at": datetime.now(timezone.utc).isoformat()
        })


def get_request_source_state_publisher(redis: Redis):
    return RequestSourceStatePublisher(redis)


RequestSourceStatePub = Annotated[RequestSourceStatePublisher, Depends(get_request_source_state_publisher)]


def get_request_source_state_manager(publisher: RequestSourceStatePub):
    return RequestSourceStateManager(publisher)


RequestSourceStateMan = Annotated[RequestSourceStateManager, Depends(get_request_source_state_manager)]
