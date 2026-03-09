from typing import ClassVar

from pydantic import BaseModel, Field


class WgGesuchtListingQuery(BaseModel):
    SORTING_MAP: ClassVar[dict] = {
        "date_created": '0',
        "price": '1'
    }
    ESTATE_TYPE_MAP: ClassVar[dict] = {
        "house": ['3'],
        "apartment": ['1', '2']
    }

    city_id: str = Field(description='City id')
    city_name: str = Field(description='City name')

    rMax: int = Field(description='Max rent price eur')
    sMin: int = Field(description='Min meters squared area size')

    noDeact: int = Field(default=1)

    categories: list[str] = Field(description='Estate types')

    sort_order: int = Field(default=0, description='Sort order')
    sort_column: int = Field(default=0, description='Sort column')

    @classmethod
    def map_sort_column(cls, sort_by: str):
        return cls.SORTING_MAP[sort_by]

    @classmethod
    def map_estate_type(cls, estate_type: str):
        return cls.ESTATE_TYPE_MAP[estate_type]
