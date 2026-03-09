from datetime import datetime, timezone, timedelta
from typing import Annotated

from fastapi import Depends

from src.infrastructure.redis.di import Redis
from src.infrastructure.redis.base_state_publisher import BaseStatePublisher
from src.infrastructure.db.orm import Request


class RequestStatePublisher(BaseStatePublisher):
    PREFIX = "request"
    CHANNEL = "request_events"

    @staticmethod
    def map(data: dict):
        return {
            "id": int(data.get("id", 0)),
            "status": data.get("status"),
            "interval_minutes": int(data.get("interval_minutes", 0)),
            "next_cycle": datetime.fromisoformat(data.get("next_cycle", '')),
            "sources_total": int(data.get("sources_total", 0)),
            "sources_finished": int(data.get("sources_finished", 0)),
            "found_new": int(data.get("found_new", 0)),
        }


class RequestStateManager:
    def __init__(self, publisher: RequestStatePublisher):
        self.publisher = publisher

    async def init(self, request: Request, sources_count: int):
        await self.publisher.patch(request.id, {
            "id": request.id,
            "status": request.status.value,
            "interval_minutes": request.interval_minutes,
            "next_cycle": request.next_cycle.isoformat(),
            "sources_total": sources_count,
            "sources_finished": 0,
            "found_new": 0
        })

    async def finish(self, request_id: int, source_count: int, interval_minutes: int):
        return await self.publisher.patch(request_id,
                                          {
                                              "sources_finished": source_count,
                                              "next_cycle": (datetime.now(timezone.utc) + timedelta(
                                                  minutes=interval_minutes)).isoformat()
                                          })

    async def increment_progress(self, request_id: int, found_new: int):
        state = await self.publisher.get(request_id)

        await self.publisher.patch(request_id, {
            "found_new": int(state.get("found_new", 0)) + found_new,
            "sources_finished": int(state.get("sources_finished", 0)) + 1
        })


def get_request_state_publisher(redis: Redis):
    return RequestStatePublisher(redis)


RequestStatePub = Annotated[RequestStatePublisher, Depends(get_request_state_publisher)]


def get_request_state_manager(publisher: RequestStatePub):
    return RequestStateManager(publisher)


RequestStateMan = Annotated[RequestStateManager, Depends(get_request_state_manager)]
