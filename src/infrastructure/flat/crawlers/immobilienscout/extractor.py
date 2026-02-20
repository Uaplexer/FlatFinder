from src.infrastructure.db.orm import Listing, Image, Location
from src.infrastructure.flat.crawlers.extractor import DataExtractor


class ImmobilienscoutExtractor(DataExtractor[dict, dict, Listing]):
    FALLBACK_IMAGE_URL = (
        "https://www.static-immobilienscout24.de/statpic/placeholder_house/"
        "496c95154de31a357afa978cdb7f15f0_placeholder_medium.png"
    )

    def extract(self, data):
        listings = []

        results = filter(
            lambda entry: entry.get("type") == "EXPOSE_RESULT",
            data.get("resultListItems") or []
        )

        for expose in results:
            item = expose.get("item", {})
            external_id = item.get('id')
            address = item.get('address', {})

            images = [Image(
                url=item.get('titlePicture', {}).get('preview', self.FALLBACK_IMAGE_URL),
                order_index=0
            )]

            listing_obj = Listing(
                external_id=external_id,
                portal='immobilienscout',
                url=f"https://www.immobilienscout24.de/expose/{external_id}",
                images=images,
                title=item.get('title', ''),
                energy_class=item.get('energyEfficiencyClass'),
                location=Location(
                    zip_code=address.get('postcode'),
                    latitude=address.get('lat'),
                    longitude=address.get('lon'),
                    raw=address.get('line')
                )
            )

            for attr in item.get("attributes", []):
                val = attr.get("value", "")
                if "€" in val:
                    listing_obj.price = int(val.replace("\xa0€", "").replace('.', ''))
                elif "m²" in val:
                    listing_obj.living_space_m2 = float(val.replace("\xa0m²", "").replace(',', '.'))
                elif "Zi." in val:
                    listing_obj.rooms = float(val.replace("\xa0Zi.", "").replace(',', '.'))

            listings.append(listing_obj)

        return listings

    def get_total_count(self, data: dict) -> int:
        return data.get("totalResults", 0)
