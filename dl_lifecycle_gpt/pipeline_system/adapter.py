from abc import ABC, abstractmethod
from typing import Tuple

class AdapterInterface(ABC):

    @abstractmethod
    def execute_module(self, artifact_id: str, input_path: str, output_path: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def stream_logs(self, process_id: str):
        raise NotImplementedError

    @abstractmethod
    def handle_failure(self, process_id: str, error: Exception):
        raise NotImplementedError
