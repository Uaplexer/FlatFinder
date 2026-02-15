from typing import ClassVar

from pydantic import BaseModel, Field


class ImmoweltListingQuery(BaseModel):
    DISTRIBUTION_TYPE_MAP: ClassVar[dict] = {
        'rent': 'Rent',
        'buy': 'Buy'
    }

    ESTATE_TYPE_MAP: ClassVar[dict] = {
        'house': 'House',
        'apartment': 'Apartment'
    }

    locations: list[str] = Field(description='Location ids')

    distributionTypes: list[str] = Field(serialization_alias='distributionTypes')

    estateTypes: list[str] = Field(serialization_alias='estateTypes')

    priceMin: int = Field(ge=0)
    priceMax: int = Field(ge=0)

    @classmethod
    def map_distribution_type(cls, distribution_type: str):
        return cls.DISTRIBUTION_TYPE_MAP[distribution_type]

    @classmethod
    def map_estate_type(cls, estate_type: str):
        return cls.ESTATE_TYPE_MAP[estate_type]
