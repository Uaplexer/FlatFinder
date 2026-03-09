from asyncio import sleep
from math import ceil
from time import time
from datetime import datetime, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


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


async def paginate_async(db: AsyncSession, query, page: int = 1, per_page: int = 20):
    count = await db.scalar(select(func.count()).select_from(query.subquery())) or 0
    total_pages = ceil(count / per_page) if per_page > 0 else 0
    page = total_pages if page > total_pages else page

    paginated_query = query.limit(per_page).offset(max((page - 1), 0) * per_page)
    result = await db.execute(paginated_query)
    
    if len(result.keys()) > 1:
        data = result.unique().all()
    else:
        data = result.unique().scalars().all()

    return data, count, total_pages