from dataclasses import dataclass


@dataclass(slots=True)
class LocationDTO:
    listing_id: int

    country: str
    city: str
    zip_code: str
    street: str
    district: str
