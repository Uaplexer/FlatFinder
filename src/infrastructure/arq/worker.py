from arq.connections import RedisSettings

from src.infrastructure.notifiers.telegram.tasks import send_telegram_batch
from src.core.config import settings
from src.application.request.tasks import (
    run_source_crawler_task,
    orchestrate_request_cycle,
)


class WorkerSettings:
    redis_settings = RedisSettings(
        host=settings.redis.host,
        port=settings.redis.port,
    )

    functions = [
        run_source_crawler_task,
        orchestrate_request_cycle,
        send_telegram_batch
    ]

    max_jobs = 1000
    expires_extra_ms = 315360000000
