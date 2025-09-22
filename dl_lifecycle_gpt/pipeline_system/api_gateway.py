from abc import ABC, abstractmethod
from typing import Callable, Dict, Any

class APIGatewayInterface(ABC):

    @abstractmethod
    def handle_api_request(self, endpoint: str, method: str, body: dict) -> dict:
        raise NotImplementedError