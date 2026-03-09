from logging import DEBUG
from time import perf_counter

from sqlalchemy import event
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession

from src.core.log import get_logger
from src.core.config import settings

logger = get_logger(__name__)
logger.setLevel(DEBUG)

engine = create_async_engine(url=str(settings.db.url), echo=settings.db.echo, echo_pool=settings.db.echo_pool)

async_session_maker = async_sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)

# sync_engine = engine.sync_engine
#
#
# @event.listens_for(sync_engine, 'before_cursor_execute')
# def before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
#     conn.info.setdefault('query_start_time', []).append(perf_counter())
#     logger.debug('Start Query:\n%s\n', statement)
#
#
# @event.listens_for(sync_engine, 'after_cursor_execute')
# def after_cursor_execute(conn, cursor, statement, parameters, context, executemany):
#     total = perf_counter() - conn.info['query_start_time'].pop(-1)
#     logger.debug('Query Complete!')
#     logger.debug('Total Time: %f', total)
