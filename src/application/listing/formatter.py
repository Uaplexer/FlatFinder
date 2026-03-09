from src.infrastructure.db.orm import Listing


class ListingFormatter:

    @staticmethod
    def _format_price(value: float | None) -> str:
        if value is None:
            return "N/A"
        return f"{value:,.0f} €".replace(",", " ")

    @staticmethod
    def format(listing: Listing) -> str:
        price = ListingFormatter._format_price(listing.price)

        rooms = f"{int(listing.rooms)}" if listing.rooms else "N/A"
        space = f"{listing.living_space_m2:.0f} m²" if listing.living_space_m2 else "N/A"

        available = (
            listing.available_from.strftime("%d %b %Y")
            if listing.available_from
            else "Not specified"
        )

        return (
            f"🏡 *{listing.title}*\n\n"

            f"🛏 Rooms: {rooms}\n"
            f"📐 Size: {space}\n\n"

            f"💰 Price: {price}\n"

            f"📅 Available from: {available}\n\n"

            f"🔗 {listing.url}"
        )
