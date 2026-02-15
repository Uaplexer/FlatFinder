import asyncio
import time
from typing import Annotated

from fastapi import Depends
from httpx import AsyncClient

from src.core.config import settings
from src.infrastructure.redis.di import get_redis
from src.infrastructure.notifiers.abstract_notifier import Notifier


class TelegramNotifier(Notifier):
    def __init__(self, config):
        self.config = config
        self.base_url = f"https://api.telegram.org/bot{self.config.bot_token}"
        self.client = AsyncClient()

    async def send(self, chat_id: int | str, message: str):
        payload = {
            "chat_id": chat_id,
            "text": message,
        }

        await self.client.post(
            f"{self.base_url}/sendMessage",
            json=payload
        )

    async def close(self):
        await self.client.aclose()


def get_telegram_notifier() -> TelegramNotifier:
    return TelegramNotifier(settings.telegram)


TelegramNotif = Annotated[TelegramNotifier, Depends(get_telegram_notifier)]


async def rate_limit(redis, chat_id: int):
    key = f"tg_rate:{chat_id}"

    while True:
        last = await redis.get(key)

        now = time.time()

        if not last or now - float(last) >= 1.1:
            await redis.set(key, now)
            return

        await asyncio.sleep(0.1)


async def send_telegram_batch(ctx, chat_id: int, messages: list[str]):
    redis = await get_redis()
    notifier = TelegramNotifier(settings.telegram)

    for msg in messages:
        await rate_limit(redis, chat_id)
        await notifier.send(chat_id, msg)
