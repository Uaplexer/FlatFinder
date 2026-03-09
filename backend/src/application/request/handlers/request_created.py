from src.core.log import get_logger
from src.application.request_source.state import RequestSourceStateManager
from src.application.request.state import RequestStateManager
from src.application.common.events.event_handler import EventHandler
from src.domain.request.events import RequestCreatedEvent

logger = get_logger(__name__)


class RequestCreatedHandler(EventHandler[RequestCreatedEvent]):

    def __init__(self,
                 request_state_manager: RequestStateManager,
                 request_source_state_manager: RequestSourceStateManager):
        self.request_state_manager = request_state_manager
        self.request_source_state_manager = request_source_state_manager

    async def handle(self, event: RequestCreatedEvent):
        logger.info("Request created")
        await self.request_state_manager.init(event.request, len(event.sources))

        for source in event.sources:
            await self.request_source_state_manager.init(source)
