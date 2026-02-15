from re import compile

from bs4 import BeautifulSoup

from src.infrastructure.db.orm import Listing, Location, Image
from src.infrastructure.flat.crawlers.extractor import DataExtractor


class ImmoweltExtractor(DataExtractor[dict, Listing]):
    RESULT_LIMIT = 50

    NUMBER_RE = compile(r"(\d+)")
    PRICE_RE = compile(r"(\d+)\s*€")
    ROOMS_RE = compile(r"(\d+(?:,\d+)?)\s*Zimmer")
    AREA_RE = compile(r"(\d+(?:,\d+)?)\s*m²")
    FLOOR_RE = compile(r"(?:(\d+)\.\s*Geschoss|Geschoss\s*(\d+)|\bEG\b)")

    def extract(self, raw_data):
        entries = []
        advertisements = raw_data.select("div.css-79elbk")

        for adv in advertisements:
            title_el = adv.select_one("a.css-w5uu0r")
            if not title_el or not (url := title_el.get('href', '')):
                continue

            title = title_el.get('title', '')

            price = float(m.group(1)) if (m := self.PRICE_RE.search(title)) else 0
            rooms = float(m.group(1).replace(',', '.')) if (m := self.ROOMS_RE.search(title)) else None
            area = float(m.group(1).replace(",", ".")) if (m := self.AREA_RE.search(title)) else None

            floor = None
            if f_match := self.FLOOR_RE.search(title):
                floor = int(f_match.group(1) or f_match.group(2) or 0)

            images = [
                Image(url=img.get('src'), order_index=idx)
                for idx, img in enumerate(adv.select('img.css-hc6pk4'))
                if img.get('src')
            ]

            listing = Listing(
                external_id=url[31:],  # Extracting ID from URL
                portal='immowelt',
                url=url,
                title=title,
                price=price,
                images=images,
                floor=floor,
                rooms=rooms,
                living_space_m2=area
            )

            if addr_el := adv.select_one('div.css-1ie91z9'):
                listing.location = Location(raw=addr_el.get_text(strip=True))

            entries.append(listing)

        return entries

    def get_total_count(self, raw_data: BeautifulSoup) -> int:
        element = raw_data.select_one('h1.css-11qje6p')
        if not element:
            return self.RESULT_LIMIT

        match = self.NUMBER_RE.search(element.get_text())
        return int(match.group(1)) if match else self.RESULT_LIMIT
