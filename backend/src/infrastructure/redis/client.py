from arq.connections import ArqRedis
from src.core.config import settings


redis_client = ArqRedis(host=settings.redis.host, port=settings.redis.port)