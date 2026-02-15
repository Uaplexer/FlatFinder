from contextlib import asynccontextmanager

from src.infrastructure.redis.di import get_redis
from src.application.common.events.in_memory_event_bus import build_event_bus
from src.application.request_source.state import RequestSourceStatePublisher, RequestSourceStateManager
from src.application.request.state import RequestStatePublisher, RequestStateManager
from src.application.unit_of_work.uow import UnitOfWork
from src.core.config import settings
from src.infrastructure.db.config import async_session_maker
from src.infrastructure.redis.client import redis_client
from src.core.log import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def get_request_service_context():
    async with async_session_maker() as session:
        uow = UnitOfWork(session)
        redis = await get_redis()

        event_bus = build_event_bus(uow,
                                    redis,
                                    RequestStateManager(RequestStatePublisher(redis)),
                                    RequestSourceStateManager(RequestSourceStatePublisher(redis)))

        from src.application.request.service import RequestService

        service = RequestService(
            uow,
            event_bus,
            settings.crawler,
        )

        yield service


async def run_source_crawler_task(ctx, source_id: int):
    logger.info(
        "ARQ task started: run_source_crawler_task",
        extra={"source_id": source_id},
    )

    async with get_request_service_context() as service:
        return await service.process_request_source(source_id)


async def orchestrate_request_cycle(ctx, request_id: int, interval_minutes: int):
    logger.info(
        "ARQ orchestration cycle started",
        extra={
            "request_id": request_id,
            "interval_minutes": interval_minutes,
        },
    )

    async with get_request_service_context() as service:
        await service.finish_request(request_id, interval_minutes)

        sources = await service.get_sources(request_id)

        if not sources:
            logger.warning("No active sources found", extra={"request_id": request_id})
            return "No sources"

        for source in sources:
            await redis_client.enqueue_job("run_source_crawler_task", source.id)

    await redis_client.enqueue_job(
        "orchestrate_request_cycle",
        request_id,
        interval_minutes,
        _defer_by=interval_minutes * 60,
    )

    return "Scheduled"
