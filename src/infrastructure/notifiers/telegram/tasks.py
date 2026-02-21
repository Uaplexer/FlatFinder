from src.infrastructure.notifiers.telegram.notifier import get_telegram_notifier
from src.infrastructure.redis.di import get_redis
from src.core.utils import rate_limit


async def send_telegram_batch(ctx, chat_id: int, messages: list[str]):
    redis = await get_redis()
    notifier = get_telegram_notifier()

    for msg in messages:
        await rate_limit(redis, chat_id)
        await notifier.send(chat_id, msg)
