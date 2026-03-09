from dataclasses import dataclass

from src.domain.request_source.model import RequestSource
from src.domain.request.model import Request
from src.domain.common.event import DomainEvent


@dataclass(slots=True)
class RequestCreatedEvent(DomainEvent):
    request: Request
    sources: list[RequestSource]


@dataclass(slots=True)
class RequestSourceStartedEvent(DomainEvent):
    source_id: int


@dataclass(slots=True)
class RequestSourceFailedEvent(DomainEvent):
    source_id: int
    crawler_name: str
    error: str


@dataclass(slots=True)
class RequestSourceFinishedEvent(DomainEvent):
    source_id: int
    request_id: int
    new_listings_count: int


@dataclass(slots=True)
class RequestFinishedEvent(DomainEvent):
    request_id: int
    interval_minutes: int
