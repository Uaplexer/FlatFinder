from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class BaseRepository:
    model = None

    def __init__(self, db: AsyncSession):
        self.db = db

    def _select(self):
        return select(self.model)
