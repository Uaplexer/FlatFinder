from math import ceil
from typing import Generic, TypeVar, Sequence

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

T = TypeVar("T")


class PaginationBase(Generic[T]):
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
    async def paginate_async(db: AsyncSession, query, page: int, per_page: int):
        count = await db.scalar(select(func.count()).select_from(query.subquery())) or 0
        total_pages = ceil(count / per_page) if per_page > 0 else 0
        page = total_pages if page > total_pages else page

        paginated_query = query.limit(per_page).offset(max((page - 1), 0) * per_page)
        data = (await db.execute(paginated_query)).unique().scalars().all()

        return PaginationBase(
            items=data,
            page=page,
            page_size=per_page,
            total=count,
            total_pages=total_pages,
        )
