from httpx import AsyncClient

from src.infrastructure.flat.crawlers.immowelt.schemas import ImmoweltListingQuery
from src.infrastructure.flat.crawlers.translator import QueryTranslator


class ImmoweltTranslator(QueryTranslator[dict, ImmoweltListingQuery]):
    LOCATION_API_URL = 'https://www.immowelt.de/search-mfe-bff/autocomplete'
    from src.infrastructure.flat.crawlers.crawler import Crawler
    HEADERS = Crawler.HEADERS

    def translate(self, query: dict) -> ImmoweltListingQuery:
        return ImmoweltListingQuery(
            locations=[query['city']],
            distributionTypes=[
                ImmoweltListingQuery.map_distribution_type(dt) for dt in query['distribution_types']
            ],
            estateTypes=[
                ImmoweltListingQuery.map_estate_type(et) for et in query['estate_types']
            ],
            priceMin=query['price_min'],
            priceMax=query['price_max']
        )

    async def pre_process_query(self, query: dict, client: AsyncClient) -> dict:
        data = {
            'limit': 1,
            'locale': 'de',
            'parentTypes': ["STRT", "AD09", "NBH2", "AD08", "AD06", "AD04", "POCO", "AD02"],
            'placeTypes': ["STRT", "AD09", "NBH2", "AD08", "AD06", "AD04", "POCO", "AD02"],
            'text': query['city']
        }

        response = await client.post(
            self.LOCATION_API_URL,
            headers=self.HEADERS,
            json=data,
            timeout=30
        )
        locations = response.json()

        if locations:
            query['city'] = locations[0]['id']

        return query
