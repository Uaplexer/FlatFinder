from sqlalchemy.orm import Mapped

from src.infrastructure.db.const import int_pk
from src.domain.common.base import Base


class BaseEntity(Base):
    __abstract__ = True

    id: Mapped[int_pk]
