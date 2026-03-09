from typing import Optional, TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.infrastructure.db.const import str_512, str_128
from src.domain.common.base_entity import BaseEntity

if TYPE_CHECKING:
    from src.infrastructure.db.orm import Listing


class Image(BaseEntity):
    __tablename__ = 'images'

    listing_id: Mapped[int] = mapped_column(ForeignKey('listings.id', ondelete='CASCADE'))

    url: Mapped[str_512]

    type: Mapped[Optional[str_128]] = mapped_column(nullable=True)

    order_index: Mapped[int]

    listing: Mapped['Listing'] = relationship(back_populates='images')

