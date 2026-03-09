from typing import Optional

from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.const import datetime_tz
from src.domain.common.base_entity import BaseEntity
from src.core.utils import get_utc_now


class AuditableEntity(BaseEntity):
    __abstract__ = True

    created_at: Mapped[Optional[datetime_tz]] = mapped_column(default=get_utc_now)
    updated_at: Mapped[Optional[datetime_tz]] = mapped_column(default=get_utc_now, onupdate=get_utc_now)
