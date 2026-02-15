from asyncio import sleep
from time import time
from datetime import datetime, timezone


def get_utc_now():
    return datetime.now(timezone.utc)


async def rate_limit(redis, chat_id: int):
    key = f"tg_rate:{chat_id}"

    while True:
        last = await redis.get(key)

        now = time()

        if not last or now - float(last) >= 1.1:
            await redis.set(key, now)
            return

        await sleep(0.1)
