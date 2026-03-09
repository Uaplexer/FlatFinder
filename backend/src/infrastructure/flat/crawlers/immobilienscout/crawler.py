from httpx import AsyncClient

from src.core.log import get_logger
from src.infrastructure.db.orm import Listing
from src.infrastructure.flat.crawlers.crawler import Crawler
from src.infrastructure.flat.crawlers.immobilienscout.schemas import ImmobilienscoutListingQuery
from src.infrastructure.flat.crawlers.immobilienscout.extractor import ImmobilienscoutExtractor
from src.infrastructure.flat.crawlers.immobilienscout.translator import ImmobilienscoutTranslator

logger = get_logger(__name__)


class Immobilienscout(Crawler[dict, ImmobilienscoutListingQuery, Listing]):
    NAME = 'immobilienscout'
    FETCH_URL = 'https://api.mobile.immobilienscout24.de/search/list?'
    RESULT_LIMIT = 50

    HEADERS = {
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "ImmoScout_27.3_26.0_._"

    }

    def __init__(self):
        super().__init__(translator=ImmobilienscoutTranslator(), extractor=ImmobilienscoutExtractor())

    async def _fetch_page(self, url: str, page: int, client: AsyncClient) -> dict:
        data: dict[str, list | dict] = {
            "supportedResultListType": [],
            "userData": {}
        }

        fetch_url = f"{url}&pagenumber={page}"

        response = await client.post(
            fetch_url,
            headers=self.HEADERS,
            json=data,
            timeout=30
        )

        response.raise_for_status()
        return response.json()
