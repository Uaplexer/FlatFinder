from src.application.unit_of_work.uow import UnitOfWork
from src.application.common.events.event_handler import EventHandler
from src.domain.request.events import RequestFinishedEvent
from src.application.request.state import RequestStateManager, RequestStatePublisher


class RequestCycleFinishedHandler(EventHandler[RequestFinishedEvent]):

    def __init__(self, uow: UnitOfWork, request_state_manager: RequestStateManager):
        self.uow = uow
        self.request_state_manager = request_state_manager

    async def handle(self, event: RequestFinishedEvent):
        async with self.uow:
            request = await self.uow.requests.get_by_id(event.request_id)
            if not request:
                return

            request_state = RequestStatePublisher.map(
                await self.request_state_manager.finish(event.request_id, 0, request.interval_minutes))

            request.status = request_state.get("status")
            request.next_cycle = request_state.get("next_cycle")
            request.found_new = request_state.get("found_new")
            request.sources_finished = request_state.get("sources_finished")
            request.sources_total = request_state.get("sources_total")

            await self.uow.commit()
