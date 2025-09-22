from abc import ABC, abstractmethod
from typing import Dict
from .models import Event

class OrchestratorInterface(ABC):

    @abstractmethod
    def start_pipeline(self, pipeline_id: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def on_module_finished(self, event: Event) -> None:
        raise NotImplementedError

    @abstractmethod
    def monitor_execution(self, pipeline_id: str) -> dict:
        raise NotImplementedError

    @abstractmethod
    def trigger_by_event(self, data_event: Event) -> str:
        raise NotImplementedError