from enum import Enum


class ListingOrderType(str, Enum):
    DateCreated = 'date_created'
    Price = 'price'
    RoomCount = 'room_count'
    LivingSpace = 'living_space'


class ListingPriceType(str, Enum):
    CalculatedTotalRent = 'calculatedtotalrent'
    RentPerMonth = 'rentpermonth'


class ListingDistributionType(str, Enum):
    Rent = 'rent'
    Buy = 'buy'


class ListingEstateType(str, Enum):
    House = 'house'
    Apartment = 'apartment'
