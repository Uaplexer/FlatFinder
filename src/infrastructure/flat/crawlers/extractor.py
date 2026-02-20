from abc import abstractmethod, ABC
from typing import Sequence

class DataExtractor[RawData, ProcessedData, Item](ABC):

    def post_fetch_hook(self, raw_data: RawData) -> ProcessedData:
        return raw_data

    @abstractmethod
    def extract(self, data: ProcessedData) -> Sequence[Item]:
        ...

    @abstractmethod
    def get_total_count(self, data: ProcessedData) -> int:
        ...
