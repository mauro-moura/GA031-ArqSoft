from typing import Dict, Any, Iterator
import uuid

from pipeline_system.interfaces.adapter import ArtifactFabricInterface

class DummyArtifactFabric(ArtifactFabricInterface):
    def __init__(self):
        self.processes: Dict[str, Dict[str, Any]] = {}

    def prepare_environment(self, module, params: Dict[str, Any]) -> bool:
        return module.check_installation()

    def execute_module(self, module, input_path: str, output_path: str, params: Dict[str, Any]) -> str:
        process_id = str(uuid.uuid4())
        self.processes[process_id] = {"status": "running"}
        module.run(input_path, output_path, params)
        self.processes[process_id]["status"] = "finished"
        return process_id

    def stream_logs(self, process_id: str) -> Iterator[str]:
        yield f"Process {process_id} started"
        yield f"Process {process_id} finished"

    def get_status(self, process_id: str) -> Dict[str, Any]:
        return self.processes.get(process_id, {"status": "not_found"})

    def handle_failure(self, process_id: str, error: Exception) -> Dict[str, Any]:
        self.processes[process_id] = {"status": "failed", "error": str(error)}
        return self.processes[process_id]
