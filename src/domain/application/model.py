from typing import Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.const import str_128, datetime_tz, text
from src.domain.common.auditable_entity import AuditableEntity


class Application(AuditableEntity):
    __tablename__ = 'applications'

    listing_id: Mapped[int] = mapped_column(ForeignKey('listings.id'), index=True)
    provider_id: Mapped[int] = mapped_column(ForeignKey('providers.id'), index=True)

    status: Mapped[str_128]

    contacted_at: Mapped[datetime_tz]

    last_reply_at: Mapped[Optional[datetime_tz]]

    auto_sent: Mapped[bool]
    notes: Mapped[text]