from typing import Annotated
from arq import ArqRedis
from fastapi import Depends
from src.infrastructure.redis.client import redis_client


async def get_redis() -> ArqRedis:
    return redis_client


Redis = Annotated[ArqRedis, Depends(get_redis)]
