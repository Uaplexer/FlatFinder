from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Any
from urllib.parse import urlencode

from httpx import AsyncClient

from src.infrastructure.flat.crawlers.extractor import R, DataExtractor
from src.infrastructure.flat.crawlers.translator import Q, QueryTranslator
from src.core.log import get_logger

logger = get_logger(__name__)

T = TypeVar("T")


class Crawler(ABC, Generic[T, Q, R]):
    NAME: str
    FETCH_URL: str
    RESULT_LIMIT: int = 100

    HEADERS = {
        'Connection': 'keep-alive',
        'Pragma': 'no-cache',
        'Cache-Control': 'no-cache',
        'Upgrade-Insecure-Requests': '1',
        'Accept': 'text/html,application/xhtml+xml,application/xml;'
                  'q=0.9,image/webp,image/apng,*/*;q=0.8,'
                  'application/signed-exchange;v=b3;q=0.9',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-User': '?1',
        'Sec-Fetch-Dest': 'document',
        'Accept-Language': 'en-US,en;q=0.9',
    }

    def __init__(self,
                 translator: QueryTranslator = QueryTranslator(),
                 extractor: DataExtractor = DataExtractor(),
                 client: AsyncClient = None):

        self.client = client
        self.translator = translator
        self.extractor = extractor

    def construct_fetch_url(self, translated_query: Any, additional_path: str = "") -> str:
        query_dict = translated_query.model_dump(exclude_none=True)
        for k, v in query_dict.items():
            if isinstance(v, list):
                query_dict[k] = ",".join(v)

        return f"{self.FETCH_URL}{additional_path}{urlencode(query_dict)}"

    def get_start_page(self) -> int:
        return 1

    async def get_results(self, query: dict) -> list[R]:
        async with (self.client or AsyncClient()) as client:
            query = await self.translator.pre_process_query(query, client)

            translated_query = self.translator.translate(query)
            api_url = self.construct_fetch_url(translated_query)

            all_results = []
            page = self.get_start_page()

            while len(all_results) < self.RESULT_LIMIT:
                raw_page = await self._fetch_page(api_url, page, client)
                if not raw_page:
                    break

                processed = self.extractor.post_fetch_hook(raw_page)
                new_items = self.extractor.extract(processed)

                if not new_items:
                    break

                all_results.extend(new_items)
                page += 1

            return all_results

    @abstractmethod
    async def _fetch_page(self, url: str, page: int, client: AsyncClient) -> T:
        """Subclass implements specific GET/POST and returns raw data (Soup or Dict)"""
        ...
