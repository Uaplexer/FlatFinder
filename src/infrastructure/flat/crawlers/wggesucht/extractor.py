import re
from json import loads

from bs4 import BeautifulSoup

from src.core.log import get_logger
from src.infrastructure.db.orm import Listing, Location, Image
from src.infrastructure.flat.crawlers.extractor import DataExtractor

logger = get_logger(__name__)


class WgGesuchtExtractor(DataExtractor[BeautifulSoup, dict, Listing]):
    RESULT_LIMIT = 50
    EXTERNAL_ID_PATTERN = re.compile(r"\.(\d+)\.html")
    TOTAL_COUNT_PATTERN = re.compile(r":\s*(\d+)\s+Angebote")

    def extract(self, data: dict):
        results = []
        items = data.get("mainEntity", {}).get("itemListElement", [])

        for element in items:
            item = element.get("item")
            if not item:
                continue

            url = item.get("url")
            match = self.EXTERNAL_ID_PATTERN.search(url)

            if not match:
                continue

            address = item.get("mainEntity", {}).get("address", {})

            listing = Listing(
                external_id=match.group(1),
                title=item.get("name"),
                portal='wggesucht',
                url=url,
                price=float(item.get("offers", {}).get("price", 0)),
                location=Location(
                    city=address.get("addressLocality"),
                    zip_code=address.get("postalCode"),
                    street=address.get("streetAddress"),
                ),
            )

            if img := item.get("image"):
                listing.images = [Image(url=img, order_index=0)]

            results.append(listing)

        return results

    def post_fetch_hook(self, raw_data: BeautifulSoup) -> dict:
        for script in raw_data.select('script[type="application/ld+json"]'):
            try:
                data = script.text.strip()

                data = re.sub(r";\s*$", "", data)

                data = loads(data)

                if isinstance(data, dict):
                    data = [data]

                for obj in data:
                    if obj.get("@type") == "CollectionPage":
                        return obj

            except Exception as e:
                logger.warning(f"[WG-GESUCHT] JSON-LD parse failed: {e}")

    def get_total_count(self, data: BeautifulSoup) -> int:
        total_count_title = data.select_one("h1.list-view-title")

        if not total_count_title:
            return self.RESULT_LIMIT

        text = total_count_title.get_text(strip=True)

        match = re.search(self.TOTAL_COUNT_PATTERN, text)
        if not match:
            return self.RESULT_LIMIT

        return int(match.group(1))

