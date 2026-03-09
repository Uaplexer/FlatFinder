from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.utils import paginate_async


class PaginationBase[T]:
    items: Sequence[T]
    page: int = 1
    page_size: int = 10
    total: int = 0
    total_pages: int = 0

    def __init__(self, items: Sequence[T], page: int, page_size: int, total: int, total_pages: int):
        self.items = items
        self.page = page
        self.page_size = page_size
        self.total = total
        self.total_pages = total_pages

    @staticmethod
    async def paginate_async(db: AsyncSession, query, page: int = 1, per_page: int = 20):
        data, count, total_pages = await paginate_async(db, query)

        return PaginationBase(
            items=data,
            page=page,
            page_size=per_page,
            total=count,
            total_pages=total_pages,
        )
