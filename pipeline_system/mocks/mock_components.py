from typing import List, Dict
from ..models import Pipeline, ArtifactId, StatusResponse, Event, ValidationResult
from pipeline_system.interfaces.frontend import FrontendInterface
from pipeline_system.interfaces.api_gateway import APIGatewayInterface
from pipeline_system.interfaces.orchestrator import OrchestratorInterface
from pipeline_system.interfaces.adapter import ArtifactFabricInterface
from pipeline_system.interfaces.datalake import DataLakeInterface
from pipeline_system.interfaces.message_bus import MessageBusInterface
from pipeline_system.interfaces.notification import NotificationServiceInterface
from pipeline_system.interfaces.external_module import ExternalModuleInterface

class MockDataLake(DataLakeInterface):
    def __init__(self):
        self._store = {}

    def store_artifact(self, artifact_path: str) -> str:
        aid = f"artifact://{len(self._store)+1}"
        self._store[aid] = artifact_path
        return aid

    def get_input_path(self, module_id: str) -> str:
        return f"/tmp/input/{module_id}"

    def write_output(self, module_id: str, data_path: str) -> str:
        return f"/tmp/output/{module_id}"

    def query_artifacts(self, query: str) -> List[str]:
        return list(self._store.keys())

class MockMessageBus(MessageBusInterface):
    def __init__(self):
        self.logs = []
        self.subscribers: Dict[str, List] = {}

    def publish_event(self, event_type: str, payload: dict) -> None:
        self.logs.append({"type": event_type, "payload": payload})
        for cb in self.subscribers.get(event_type, []):
            cb(payload)

    def subscribe_to_event(self, event_type: str, callback) -> str:
        self.subscribers.setdefault(event_type, []).append(callback)
        return f"sub://{event_type}/{len(self.subscribers[event_type])}"

    def get_event_logs(self, event_type: str) -> List[dict]:
        return [l for l in self.logs if l["type"] == event_type]

class MockExternalModule(ExternalModuleInterface):
    def run(self, input_path: str, output_path: str) -> None:
        # pretend to transform input to output
        return None

    def validate_params(self, params: dict) -> ValidationResult:
        return ValidationResult(valid=True, errors=[])

    def cleanup(self) -> None:
        return None

class MockAdapter(ArtifactFabricInterface):
    def __init__(self, message_bus: MessageBusInterface):
        self.message_bus = message_bus

    def execute_module(self, artifact_id: str, input_path: str, output_path: str) -> str:
        pid = f"proc-{artifact_id}"
        self.message_bus.publish_event("process_started", {"pid": pid})
        return pid

    def stream_logs(self, process_id: str):
        yield from []

    def handle_failure(self, process_id: str, error: Exception):
        self.message_bus.publish_event("process_failed", {"pid": process_id, "error": str(error)})

class MockOrchestrator(OrchestratorInterface):
    def __init__(self, adapter: ArtifactFabricInterface, datalake: DataLakeInterface, bus: MessageBusInterface):
        self.adapter = adapter
        self.datalake = datalake
        self.bus = bus

    def start_pipeline(self, pipeline_id: str) -> str:
        aid = self.datalake.store_artifact(f"/tmp/{pipeline_id}.tar.gz")
        pid = self.adapter.execute_module(aid, 
                                          self.datalake.get_input_path(pipeline_id),
                                          self.datalake.write_output(pipeline_id, "/tmp/out"))
        self.bus.publish_event("pipeline_started", {"pipeline_id": pipeline_id, "process_id": pid})
        return pid

    def on_module_finished(self, event: Event) -> None:
        self.bus.publish_event("module_finished", event.payload)

    def monitor_execution(self, pipeline_id: str) -> dict:
        return {"pipeline_id": pipeline_id, "status": "running"}

    def trigger_by_event(self, data_event: Event) -> str:
        return "pipeline-123"

class MockAPIGateway(APIGatewayInterface):
    def __init__(self, orchestrator: OrchestratorInterface, datalake: DataLakeInterface):
        self.orchestrator = orchestrator
        self.datalake = datalake

    def handle_api_request(self, endpoint: str, method: str, body: dict) -> dict:
        if endpoint == "/start" and method == "POST":
            pid = self.orchestrator.start_pipeline(body.get("pipeline_id", "unknown"))
            return {"status": "ok", "process_id": pid}
        return {"status": "unknown_endpoint"}

class MockFrontend(FrontendInterface):
    def __init__(self, api_gateway: APIGatewayInterface):
        self.api = api_gateway

    def load_pipelines(self) -> List[Pipeline]:
        return [Pipeline(id="p1", name="demo", nodes=["n1", "n2"]) ]

    def submit_artifact(self, file_path: str, config: dict) -> ArtifactId:
        return ArtifactId(id=self.api.handle_api_request("/upload", "POST", {"file": file_path}).get("id", "a1"))

    def start_pipeline(self, pipeline_id: str) -> StatusResponse:
        r = self.api.handle_api_request("/start", "POST", {"pipeline_id": pipeline_id})
        return StatusResponse(status=r.get("status"), detail={"process_id": r.get("process_id")})

    def render_status(self, pipeline_id: str) -> dict:
        return {"pipeline_id": pipeline_id, "status": "rendered"}

    def notify_user(self, event: Event) -> None:
        return None