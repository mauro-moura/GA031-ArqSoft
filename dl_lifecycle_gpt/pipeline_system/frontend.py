from typing import List
from abc import ABC, abstractmethod
from .models import Pipeline, ArtifactId, StatusResponse, Event

class FrontendInterface(ABC):

    @abstractmethod
    def load_pipelines(self) -> List[Pipeline]:
        raise NotImplementedError

    @abstractmethod
    def submit_artifact(self, file_path: str, config: dict) -> ArtifactId:
        raise NotImplementedError

    @abstractmethod
    def start_pipeline(self, pipeline_id: str) -> StatusResponse:
        raise NotImplementedError

    @abstractmethod
    def render_status(self, pipeline_id: str) -> dict:
        raise NotImplementedError

    @abstractmethod
    def notify_user(self, event: Event) -> None:
        raise NotImplementedError