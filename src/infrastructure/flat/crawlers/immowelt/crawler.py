from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from httpx import AsyncClient

from src.infrastructure.db.orm import Listing
from src.infrastructure.flat.crawlers.immowelt.schemas import ImmoweltListingQuery
from src.infrastructure.flat.crawlers.immowelt.extractor import ImmoweltExtractor
from src.infrastructure.flat.crawlers.immowelt.translator import ImmoweltTranslator
from src.infrastructure.flat.crawlers.crawler import Crawler


ua = UserAgent()


class Immowelt(Crawler[BeautifulSoup, ImmoweltListingQuery, Listing]):
    NAME = 'immowelt'
    FETCH_URL = 'https://www.immowelt.de/classified-search?'

    def __init__(self):
        super().__init__(translator=ImmoweltTranslator(), extractor=ImmoweltExtractor())
        self.HEADERS = {**self.HEADERS, 'User-Agent': ua.random}

    async def _fetch_page(self, url: str, page: int, client: AsyncClient) -> BeautifulSoup:
        response = await client.get(
            f"{url}&page={page}",
            headers=self.HEADERS,
            timeout=30
        )
        response.raise_for_status()
        return BeautifulSoup(response.content, 'lxml')
