from enum import Enum
from typing import ClassVar, Literal

from pydantic import Field, BaseModel, ConfigDict, field_validator, field_serializer

from src.application.listing.enums import ListingPriceType


class ImmobilienscoutListingSortType(str, Enum):
    Newest = '-firstactivation'
    PriceDescending = '-price'
    PriceAscending = 'price'
    RoomCountDescending = '-rooms'
    RoomCountAscending = 'rooms'
    LivingSpaceDescending = '-livingspace'
    LivingSpaceAscending = 'livingspace'


class ImmobilienscoutListingQuery(BaseModel):
    """Pydantic model to validate and transform an Immoscout search URL"""

    SORTING_MAP: ClassVar[dict] = {
        "newest": "-firstactivation",  # newest offer first
        "price_descending": "-price",  # price descending
        "price_ascending": "price",  # price ascending
        "room_count_descending": "-rooms",  # number of rooms descending
        "room_count_ascending": "rooms",  # number of rooms ascending
        "living_space_descending": "-livingspace",  # living space descending
        "living_space_ascending": "livingspace"  # living space ascending
    }

    REAL_ESTATE_TYPE_TO_APARTMENT_EQUIPMENT_MAP: ClassVar[dict] = {
        # Category "Balkon/Terrasse"
        "wohnung-mit-balkon-mieten": {"equipment": ["balcony"]},
        "wohnung-mit-garten-mieten": {"equipment": ["garden"]},
        # Category "Wohnungstyp"
        "souterrainwohnung-mieten": {"apartmenttypes": ["halfbasement"]},
        "erdgeschosswohnung-mieten": {"apartmenttypes": ["groundfloor"]},
        "hochparterrewohnung-mieten": {"apartmenttypes": ["raisedgroundfloor"]},
        "etagenwohnung-mieten": {"apartmenttypes": ["apartment"]},
        "loft-mieten": {"apartmenttypes": ["loft"]},
        "maisonette-mieten": {"apartmenttypes": ["maisonette"]},
        "terrassenwohnung-mieten": {"apartmenttypes": ["terracedflat"]},
        "penthouse-mieten": {"apartmenttypes": ["penthouse"]},
        "dachgeschosswohnung-mieten": {"apartmenttypes": ["roofstorey"]},
        # Category "Ausstattung"
        "wohnung-mit-garage-mieten": {"equipment": ["parking"]},
        "wohnung-mit-einbaukueche-mieten": {"equipment": ["builtinkitchen"]},
        "wohnung-mit-keller-mieten": {"equipment": ["cellar"]},
        # Category "Merkmale"
        "neubauwohnung-mieten": {"newbuilding": "true"},
        "barrierefreie-wohnung-mieten": {"equipment": ["handicappedaccessible"]}
    }

    model_config = ConfigDict(serialize_by_alias=True)

    apartmenttypes: list[str] | None = Field(title="Wohnungstyp", default=None)
    constructionyear: str | None = Field(title="Baujahr", default=None)
    energyefficiencyclasses: list[str] | None = Field(title="Energieeffizienzklasse", default=None)
    equipment: list[str] | None = Field(title="Ausstattung", default=None)
    exclusioncriteria: list[str] | None = Field(title="Objektart", default=None)
    floor: str | None = Field(title="Etage", default=None)
    geocodes: str | None = Field(
        description="Path following '/Suche/' up to second to last element", default=None
    )
    geocoordinates: str | None = Field(
        description="Geocoordinates for radius-based search", default=None
    )
    haspromotion: bool | None = Field(title="Wohnberechtigungsschein (WBS)", default=None)
    heatingtypes: list[str] | None = Field(title="Heizungsart", default=None)
    livingspace: str | None = Field(title="Wohnfläche in m²", default=None)
    minimuminternetspeed: int | None = Field(title="Internetgeschwindigkeit", default=None)
    newbuilding: bool | None = Field(title="Neubau", default=None)
    numberofrooms: str | None = Field(title="Zimmer", default=None)
    pagesize: int = Field(description="Results per page", default=20)
    petsallowedtypes: list[str] | None = Field(title="Haustiere", default=None)
    price: str | None = Field(title="Kalt/Warmmiete in €", default=None)
    pricetype: ListingPriceType = Field(
        description="Warm or net rent",
        default=ListingPriceType.CalculatedTotalRent.value
    )

    realestatetype: Literal['houserent', 'housebuy', 'apartmentrent', 'apartmentbuy'] = Field(
        description="Real estate and contract type",
    )
    searchtype: Literal["region", "radius"] = Field(
        description="Radius or region based search",
        serialization_alias="searchType"
    )
    sorting: ImmobilienscoutListingSortType = Field(
        description="Sorting type identifier",
        default=ImmobilienscoutListingSortType.Newest.value,
        validate_default=True
    )

    @field_validator(
        "sorting",
        mode="after"
    )
    @classmethod
    def map_sorting_type(cls, sorting_type: str) -> str:
        """Maps sorting type ID to API parameter"""
        try:
            return cls.SORTING_MAP[sorting_type]
        except KeyError as e:
            return "-firstactivation"

    @field_serializer(
        "haspromotion",
        "newbuilding"
    )
    @classmethod
    def serialize_booleans(cls, value: bool) -> str:
        """Converts Python-type booleans to JSON equivalents"""
        return "true" if value else "false"
