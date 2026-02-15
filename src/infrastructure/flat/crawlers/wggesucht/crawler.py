import re
from bs4 import BeautifulSoup
from httpx import AsyncClient

from src.core.log import get_logger
from src.infrastructure.db.orm import Listing
from src.infrastructure.flat.crawlers.crawler import Crawler
from src.infrastructure.flat.crawlers.wggesucht.schemas import WgGesuchtListingQuery
from src.infrastructure.flat.crawlers.wggesucht.translator import WgGesuchtTranslator
from src.infrastructure.flat.crawlers.wggesucht.extractor import WgGesuchtExtractor

logger = get_logger(__name__)


class Wggesucht(Crawler[BeautifulSoup, WgGesuchtListingQuery, Listing]):
    NAME = "wggesucht"
    FETCH_URL = "https://www.wg-gesucht.de"

    PAGE_PATTERN = re.compile(r"\.1\.(\d+)\.html")

    def __init__(self):
        super().__init__(translator=WgGesuchtTranslator(), extractor=WgGesuchtExtractor())

    async def _fetch_page(self, url: str, page: int, client: AsyncClient) -> BeautifulSoup:
        paged_url = self.PAGE_PATTERN.sub(f".1.{page}.html", url)

        if f".1.{page}.html" not in paged_url:
            logger.warning(
                f"[WG-GESUCHT] Pagination substitution failed for url={url}"
            )

        final_url = f"{paged_url}&pagination={page}"

        response = await client.get(
            final_url,
            headers=self.HEADERS,
            timeout=30,
            follow_redirects=True,
        )

        response.raise_for_status()
        return BeautifulSoup(response.content, "lxml")

    def construct_fetch_url(self, translated_query: WgGesuchtListingQuery, additional_path: str = "") -> str:
        category_map = {
            "1": ("1-zimmer-wohnungen", "1"),
            "2": ("wohnungen", "2"),
            "3": ("haeuser", "3"),
        }

        path_pieces = []
        cat_codes = []

        for key, (path, code) in category_map.items():
            if key in translated_query.categories:
                path_pieces.append(path)
                cat_codes.append(code)

        seo_path = (
            f"/{'-und-'.join(path_pieces)}"
            f"-in-{translated_query.city_name}"
            f".{translated_query.city_id}."
            f"{'+'.join(cat_codes)}.1.0.html?"
        )

        return super().construct_fetch_url(translated_query, seo_path)

    def get_start_page(self) -> int:
        return 0
