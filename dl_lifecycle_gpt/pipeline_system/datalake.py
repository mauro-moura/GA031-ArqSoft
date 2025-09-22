from abc import ABC, abstractmethod
from typing import List

class DataLakeInterface(ABC):

    @abstractmethod
    def store_artifact(self, artifact_path: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_input_path(self, module_id: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def write_output(self, module_id: str, data_path: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def query_artifacts(self, query: str) -> List[str]:
        raise NotImplementedError