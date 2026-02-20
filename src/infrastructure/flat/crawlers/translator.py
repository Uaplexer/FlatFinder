from abc import ABC, abstractmethod


class QueryTranslator[QueryModel](ABC):

    async def pre_process_query(self, query: dict, client) -> dict:
        return query

    @abstractmethod
    def translate(self, query: dict) -> QueryModel:
        ...
