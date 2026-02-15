from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.application.request.enums import RequestStatus
from src.infrastructure.db.const import datetime_tz
from src.domain.common.base_entity import BaseEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import Request


class RequestSource(BaseEntity):
    __tablename__ = "request_sources"

    crawler_name: Mapped[str]

    status: Mapped[RequestStatus] = mapped_column(default=RequestStatus.pending)

    found_new: Mapped[int] = mapped_column(default=0)

    started_at: Mapped[datetime_tz | None]
    finished_at: Mapped[datetime_tz | None]

    error_message: Mapped[str | None]

    request_id: Mapped[int] = mapped_column(
        ForeignKey("requests.id", ondelete="CASCADE")
    )

    request: Mapped['Request'] = relationship(back_populates='sources')
