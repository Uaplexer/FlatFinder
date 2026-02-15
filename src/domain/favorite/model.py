from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.domain.common.auditable_entity import AuditableEntity
from src.infrastructure.db.orm import Listing


class Favorite(AuditableEntity):
    __tablename__ = "favorites"

    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id", ondelete='CASCADE'))

    listing: Mapped['Listing'] = relationship(back_populates='favorites')
