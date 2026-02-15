from src.application.request_source.state import RequestSourceStateManager
from src.application.request.state import RequestStateManager
from src.application.common.events.event_handler import EventHandler
from src.domain.request.events import RequestSourceFinishedEvent


class RequestSourceFinishedHandler(EventHandler[RequestSourceFinishedEvent]):

    def __init__(self,
                 request_state_manager: RequestStateManager,
                 request_source_state_manager: RequestSourceStateManager):
        self.request_state_manager = request_state_manager
        self.request_source_state_manager = request_source_state_manager

    async def handle(self, event: RequestSourceFinishedEvent):
        await self.request_source_state_manager.finish(
            event.source_id,
            event.new_listings_count
        )

        await self.request_state_manager.increment_progress(
            event.request_id,
            event.new_listings_count
        )
