from typing import List, TYPE_CHECKING

from sqlalchemy.orm import Mapped, relationship

from src.infrastructure.db.const import str_256, str_512, str_128
from src.domain.common.base_entity import BaseEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import Listing


class Provider(BaseEntity):
    __tablename__ = 'providers'

    name: Mapped[str_256]
    company_name: Mapped[str_256]
    provider_type: Mapped[str_256]  # private | agency
    website: Mapped[str_512]
    phone: Mapped[str_128]
    email: Mapped[str_512]
    address: Mapped[str_512]

    rating: Mapped[float]
    reviews_count: Mapped[int]

    listings: Mapped[List['Listing']] = relationship(back_populates='provider')
