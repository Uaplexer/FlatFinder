from dataclasses import dataclass


@dataclass
class ImageDTO:
    listing_id: int

    type: str
    url: str
    order_index: int
