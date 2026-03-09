from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.infrastructure.db.const import str_256, str_512
from src.domain.common.base_entity import BaseEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import Listing


class Location(BaseEntity):
    __tablename__ = "locations"

    country: Mapped[Optional[str_256]] = mapped_column(nullable=True)
    city: Mapped[Optional[str_256]] = mapped_column(nullable=True)
    zip_code: Mapped[Optional[str_256]] = mapped_column(nullable=True)
    street: Mapped[Optional[str_256]] = mapped_column(nullable=True)
    district: Mapped[Optional[str_256]] = mapped_column(nullable=True)

    raw: Mapped[Optional[str_512]] = mapped_column(nullable=True)

    latitude: Mapped[Optional[int]] = mapped_column(nullable=True)
    longitude: Mapped[Optional[int]] = mapped_column(nullable=True)

    listing_id: Mapped[int] = mapped_column(ForeignKey('listings.id', ondelete='CASCADE'), index=True)

    listing: Mapped['Listing'] = relationship(back_populates='location')
