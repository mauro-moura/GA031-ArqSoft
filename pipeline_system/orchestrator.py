
import uuid
from typing import Dict, Any, Optional, List
from pipeline_system.models import Event, StatusResponse
from pipeline_system.interfaces.orchestrator import OrchestratorInterface

class SimpleOrchestrator(OrchestratorInterface):
    """
    Implementação simplificada do Orquestrador.
    """

    def __init__(self, message_bus=None):
        self.active_pipelines: Dict[str, Dict[str, Any]] = {}
        self.pipeline_history: Dict[str, List[Dict[str, Any]]] = {}
        self.message_bus = message_bus

    def start_pipeline(self, pipeline_id: str) -> str:
        execution_id = str(uuid.uuid4())
        self.active_pipelines[pipeline_id] = {
            "execution_id": execution_id,
            "status": "running",
            "modules": [],
            "logs": []
        }
        self.publish_event(Event(name="pipeline.started", payload={"pipeline_id": pipeline_id}))
        return execution_id

    def stop_pipeline(self, pipeline_id: str) -> bool:
        if pipeline_id in self.active_pipelines:
            self.active_pipelines[pipeline_id]["status"] = "stopped"
            self.publish_event(Event(name="pipeline.stopped", payload={"pipeline_id": pipeline_id}))
            return True
        return False

    def on_module_finished(self, event: Event) -> None:
        pipeline_id = event.payload.get("pipeline_id")
        if pipeline_id not in self.active_pipelines:
            return

        self.active_pipelines[pipeline_id]["modules"].append({
            "module": event.payload.get("module_name"),
            "status": event.payload.get("status"),
            "output": event.payload.get("output_path")
        })
        self.publish_event(event)

        if event.payload.get("is_last_module", False):
            self.active_pipelines[pipeline_id]["status"] = "finished"
            self._archive_pipeline(pipeline_id)

    def monitor_execution(self, pipeline_id: str) -> StatusResponse:
        state = self.active_pipelines.get(pipeline_id, None)
        if not state:
            return StatusResponse(
                pipeline_id=pipeline_id,
                status="not_found",
                modules=[],
                logs=[]
            )
        return StatusResponse(
            pipeline_id=pipeline_id,
            status=state["status"],
            modules=state["modules"],
            logs=state["logs"]
        )

    def trigger_by_event(self, data_event: Event) -> Optional[str]:
        if data_event.name == "datalake.new_data":
            pipeline_id = data_event.payload.get("pipeline_id")
            if pipeline_id:
                return self.start_pipeline(pipeline_id)
        return None

    def publish_event(self, event: Event) -> None:
        if self.message_bus:
            self.message_bus.publish_event(event.name, event.payload)
        else:
            print(f"[EVENT] {event.name} -> {event.payload}")

    def get_pipeline_history(self, pipeline_id: str) -> List[Dict[str, Any]]:
        return self.pipeline_history.get(pipeline_id, [])

    def _archive_pipeline(self, pipeline_id: str) -> None:
        state = self.active_pipelines.pop(pipeline_id, None)
        if state:
            if pipeline_id not in self.pipeline_history:
                self.pipeline_history[pipeline_id] = []
            self.pipeline_history[pipeline_id].append(state)

