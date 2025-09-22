from abc import ABC, abstractmethod
from typing import Callable, List

class MessageBusInterface(ABC):

    @abstractmethod
    def publish_event(self, event_type: str, payload: dict) -> None:
        raise NotImplementedError

    @abstractmethod
    def subscribe_to_event(self, event_type: str, callback: Callable) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_event_logs(self, event_type: str) -> List[dict]:
        raise NotImplementedError