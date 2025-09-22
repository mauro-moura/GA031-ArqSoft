from typing import Callable, Dict, List, Any
import uuid

from pipeline_system.interfaces.message_bus import MessageBusInterface


class InMemoryMessageBus(MessageBusInterface):
    def __init__(self):
        self.subscriptions: Dict[str, Dict[str, Callable]] = {}
        self.logs: Dict[str, List[Dict[str, Any]]] = {}

    def publish_event(self, event_type: str, payload: Dict[str, Any]) -> str:
        event_id = str(uuid.uuid4())
        event = {"id": event_id, "type": event_type, "payload": payload}

        if event_type not in self.logs:
            self.logs[event_type] = []
        self.logs[event_type].append(event)

        if event_type in self.subscriptions:
            for callback in self.subscriptions[event_type].values():
                callback(payload)

        return event_id

    def subscribe_to_event(self, event_type: str, callback: Callable[[Dict[str, Any]], None]) -> str:
        sub_id = str(uuid.uuid4())
        if event_type not in self.subscriptions:
            self.subscriptions[event_type] = {}
        self.subscriptions[event_type][sub_id] = callback
        return sub_id

    def unsubscribe_from_event(self, subscription_id: str) -> bool:
        for event_type, subs in self.subscriptions.items():
            if subscription_id in subs:
                del subs[subscription_id]
                return True
        return False

    def get_event_logs(self, event_type: str, limit: int = 100) -> List[Dict[str, Any]]:
        return self.logs.get(event_type, [])[-limit:]
