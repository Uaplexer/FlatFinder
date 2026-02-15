from src.core.log import get_logger
from src.application.request_source.state import RequestSourceStateManager
from src.application.common.events.event_handler import EventHandler
from src.domain.request.events import RequestSourceFailedEvent

logger = get_logger(__name__)


class RequestSourceFailedHandler(EventHandler[RequestSourceFailedEvent]):

    def __init__(self, request_source_state_manager: RequestSourceStateManager):
        self.request_source_state_manager = request_source_state_manager

    async def handle(self, event: RequestSourceFailedEvent):
        await self.request_source_state_manager.fail(event.source_id, event.error)
        logger.exception(
            "Crawler failed",
            extra={
                "request_source_id": event.source_id,
                "crawler": event.crawler_name
            }
        )
