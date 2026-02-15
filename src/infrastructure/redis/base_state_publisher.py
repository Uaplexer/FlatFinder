from json import dumps
from arq import ArqRedis


class BaseStatePublisher:
    PREFIX = ""
    CHANNEL = ""

    def __init__(self, redis: ArqRedis):
        self.redis = redis

    def key(self, entity_id):
        return f"{self.PREFIX}:{entity_id}"

    def channel(self, entity_id):
        return f"{self.CHANNEL}:{entity_id}"

    async def get(self, entity_id: int) -> dict:
        raw = await self.redis.hgetall(self.key(entity_id))
        return {k.decode(): v.decode() for k, v in raw.items()}

    async def set(self, entity_id: int, data: dict):
        await self.redis.hset(self.key(entity_id), mapping=data)

    async def patch(self, entity_id: int, data: dict, *, publish_full=True):
        await self.set(entity_id, data)

        payload = (
            await self.get(entity_id)
            if publish_full
            else data
        )

        await self.redis.publish(
            self.channel(entity_id),
            dumps(payload)
        )

        return payload
