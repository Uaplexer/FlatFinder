from src.application.common.events.event_handler import EventHandler
from src.application.request_source.state import RequestSourceStateManager
from src.domain.request.events import RequestSourceStartedEvent


class RequestSourceStartedHandler(EventHandler[RequestSourceStartedEvent]):
    def __init__(self, request_source_state_manager: RequestSourceStateManager):
        self.request_source_state_manager = request_source_state_manager

    async def handle(self, event: RequestSourceStartedEvent):
        await self.request_source_state_manager.start(event.source_id)
