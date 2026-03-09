from typing import Type

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class BaseRepository[T]:
    model: Type[T] | None = None

    def __init__(self, db: AsyncSession):
        self.db = db

    def _select(self):
        return select(self.model)
