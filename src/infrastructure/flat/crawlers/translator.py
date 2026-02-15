from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

Q = TypeVar("Q")


class QueryTranslator(ABC, Generic[Q]):

    async def pre_process_query(self, query: dict, client) -> dict:
        return query

    @abstractmethod
    def translate(self, query: dict) -> Q:
        ...
