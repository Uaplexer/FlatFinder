from abc import ABC, abstractmethod


class QueryTranslator[RawQuery, QueryModel](ABC):

    async def pre_process_query(self, query: RawQuery, client) -> RawQuery:
        return query

    @abstractmethod
    def translate(self, query: RawQuery) -> QueryModel:
        ...
