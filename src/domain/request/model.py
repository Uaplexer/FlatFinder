from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.application.request.enums import RequestStatus
from src.infrastructure.db.const import datetime_tz, json
from src.domain.common.base_entity import BaseEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import RequestSource


class Request(BaseEntity):
    __tablename__ = "requests"

    query: Mapped[json]

    status: Mapped[RequestStatus] = mapped_column(default=RequestStatus.pending)

    found_new: Mapped[int] = mapped_column(default=0)

    interval_minutes: Mapped[int]
    next_cycle: Mapped[datetime_tz | None]

    started_at: Mapped[datetime_tz | None]

    sources_total: Mapped[int] = mapped_column(default=0)
    sources_finished: Mapped[int] = mapped_column(default=0)

    sources: Mapped[list['RequestSource']] = relationship(
        back_populates="request",
        cascade="all, delete-orphan",
        lazy="joined",
        passive_deletes=True
    )
