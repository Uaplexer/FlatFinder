from src.infrastructure.flat.crawlers.crawler import Crawler
from src.infrastructure.flat.crawlers.translator import QueryTranslator
from src.infrastructure.flat.crawlers.wggesucht.schemas import WgGesuchtListingQuery


class WgGesuchtTranslator(QueryTranslator[WgGesuchtListingQuery]):
    LOCATION_API_URL = "https://www.wg-gesucht.de/api/location/cities/names"
    HEADERS = Crawler.HEADERS

    async def pre_process_query(self, query, client):
        resp = await client.get(
            f"{self.LOCATION_API_URL}/{query['city']}",
            headers=self.HEADERS
        )

        data = resp.json()

        if cities := data.get("_embedded", {}).get("cities"):
            query["city_name"] = query['city']
            query["city_id"] = cities[0]["city_id"]

        return query

    def translate(self, query: dict) -> WgGesuchtListingQuery:
        categories = []
        for estate_type in query["estate_types"]:
            categories.extend(
                WgGesuchtListingQuery.map_estate_type(estate_type)
            )

        return WgGesuchtListingQuery(
            city_id=query["city_id"],
            city_name=query["city_name"],
            rMax=query["price_max"],
            sMin=query["living_area_m2_min"],
            categories=categories,
            sort_column=WgGesuchtListingQuery.map_sort_column(query["sort_by"]),
            sort_order=0,
        )
