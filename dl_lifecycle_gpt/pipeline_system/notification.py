from abc import ABC, abstractmethod
from .models import Event

class NotificationServiceInterface(ABC):

    @abstractmethod
    def send_notification(self, user_id: str, event: Event) -> None:
        raise NotImplementedError