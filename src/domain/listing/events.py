from dataclasses import dataclass

from src.domain.common.event import DomainEvent
from src.domain.listing.model import Listing


@dataclass
class NewListingsFoundEvent(DomainEvent):
    listings: list[Listing]