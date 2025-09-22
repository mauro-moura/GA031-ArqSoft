from typing import Dict, Any, List
import uuid

from pipeline_system.interfaces.datalake import DataLakeInterface

class InMemoryDataLake(DataLakeInterface):
    def __init__(self, base_path=None):
        self.base_path = base_path
        self.storage: Dict[str, Dict[str, Any]] = {}

    def store_artifact(self, artifact_path: str, metadata: Dict[str, Any]) -> str:
        artifact_id = str(uuid.uuid4())
        self.storage[artifact_id] = {"path": artifact_path, "metadata": metadata}
        return artifact_id

    def get_input_path(self, module_id: str) -> str:
        return f"{self.base_path or '/tmp'}/{module_id}/input"

    def write_output(self, module_id: str, data_path: str, metadata: Dict[str, Any]) -> str:
        output_path = f"{self.base_path or '/tmp'}/{module_id}/output"
        self.storage[module_id] = {"path": data_path, "metadata": metadata}
        return output_path

    def query_artifacts(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [v for v in self.storage.values() if all(v["metadata"].get(k) == val for k, val in query.items())]

    def get_artifact(self, artifact_id: str) -> Dict[str, Any]:
        return self.storage.get(artifact_id, {})

    def delete_artifact(self, artifact_id: str) -> bool:
        return self.storage.pop(artifact_id, None) is not None
