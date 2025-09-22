from abc import ABC, abstractmethod
from .models import ValidationResult

class ExternalModuleInterface(ABC):

    @abstractmethod
    def run(self, input_path: str, output_path: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def validate_params(self, params: dict) -> ValidationResult:
        raise NotImplementedError

    @abstractmethod
    def cleanup(self) -> None:
        raise NotImplementedError