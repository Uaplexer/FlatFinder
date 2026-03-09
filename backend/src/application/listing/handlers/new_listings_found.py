from arq import ArqRedis

from src.application.listing.formatter import ListingFormatter
from src.application.common.events.event_handler import EventHandler
from src.domain.listing.events import NewListingsFoundEvent


class NewListingsFoundHandler(EventHandler[NewListingsFoundEvent]):

    def __init__(self, redis: ArqRedis, config):
        self.redis = redis
        self.config = config

    async def handle(self, event: NewListingsFoundEvent):
        for chat_id in self.config.receiver_ids:
            messages = [
                ListingFormatter.format(listing)
                for listing in event.listings
            ]

            await self.redis.enqueue_job(
                "send_telegram_batch",
                chat_id,
                messages
            )

