from slugify import slugify

from src.infrastructure.flat.crawlers.immobilienscout.schemas import ImmobilienscoutListingQuery
from src.infrastructure.flat.crawlers.translator import QueryTranslator


class ImmobilienscoutTranslator(QueryTranslator[dict, ImmobilienscoutListingQuery]):
    RESULT_LIMIT = 50

    def translate(self, query: dict):
        return ImmobilienscoutListingQuery(
            geocodes='/'.join([
                slugify(item) for item in [query['country_code'], query['state'], query['city']]
            ]),
            price=f"{query['price_min']}-{query['price_max']}",
            livingspace=f"{query['living_area_m2_min']}-{query['living_area_m2_max']}",
            realestatetype='apartmentrent',
            pagesize=self.RESULT_LIMIT,
            sorting='-firstactivation',
            searchtype='region',
        )
