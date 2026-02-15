from typing import Optional, List, TYPE_CHECKING

from sqlalchemy import UniqueConstraint, ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.infrastructure.db.const import str_256, str_128, str_1024, text, datetime_tz
from src.domain.common.auditable_entity import AuditableEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import Location
    from src.infrastructure.db.orm import Provider
    from src.infrastructure.db.orm import Image
    from src.infrastructure.db.orm import Favorite


class Listing(AuditableEntity):
    __tablename__ = "listings"
    __table_args__ = (UniqueConstraint("external_id", "portal"),)

    external_id: Mapped[str_256]
    portal: Mapped[str_128]

    url: Mapped[str_1024]

    status: Mapped[Optional[str_128]] = mapped_column(nullable=True)

    title: Mapped[str_1024]
    description: Mapped[Optional[text]] = mapped_column(nullable=True)

    price: Mapped[float]

    rent_cold: Mapped[Optional[float]] = mapped_column(nullable=True)
    rent_warm: Mapped[Optional[float]] = mapped_column(nullable=True)
    additional_costs: Mapped[Optional[float]] = mapped_column(nullable=True)

    living_space_m2: Mapped[float] = mapped_column(nullable=True)
    rooms: Mapped[Optional[float]] = mapped_column(nullable=True)

    floor: Mapped[Optional[int]] = mapped_column(nullable=True)

    property_type: Mapped[Optional[str_128]] = mapped_column(nullable=True)  # studio | apartment | house
    furnished: Mapped[Optional[str_128]] = mapped_column(nullable=True)  # unfurnished | partial | furnished

    energy_class: Mapped[Optional[str_128]] = mapped_column(nullable=True)

    heating_type: Mapped[Optional[str_128]] = mapped_column(nullable=True)

    available_from: Mapped[Optional[datetime_tz]] = mapped_column(nullable=True)

    provider_id: Mapped[Optional[int]] = mapped_column(ForeignKey("providers.id", ondelete='CASCADE'), index=True)

    provider: Mapped[Optional['Provider']] = relationship(back_populates='listings')
    location: Mapped['Location'] = relationship(back_populates='listing')

    images: Mapped[List['Image']] = relationship(back_populates='listing', cascade='all,delete')
    favorites: Mapped[List['Favorite']] = relationship(back_populates='listing', cascade='all,delete')
