from abc import ABC, abstractmethod
from typing import Generic, TypeVar, Any

T = TypeVar("T")
R = TypeVar("R")


class DataExtractor(ABC, Generic[T, R]):

    def post_fetch_hook(self, raw_data: T) -> Any:
        return raw_data

    @abstractmethod
    def extract(self, raw_data: T) -> list[R]:
        ...

    @abstractmethod
    def get_total_count(self, raw_data: T) -> int:
        ...
