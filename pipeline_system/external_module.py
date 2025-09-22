
from pipeline_system.models import ValidationResult
from pipeline_system.interfaces.external_module import ExternalModuleInterface

class DummyModule(ExternalModuleInterface):
    def install(self, params: dict) -> None:
        return None

    def check_installation(self) -> bool:
        return True

    def validate_params(self, params: dict) -> ValidationResult:
        return ValidationResult(valid=True, errors=[])

    def run(self, input_path: str, output_path: str, params: dict) -> None:
        # Simula escrita de arquivo de saída
        print(f"Running module with input={input_path}, output={output_path}, params={params}")

    def cleanup(self) -> None:
        return None

    def self_test(self) -> bool:
        return True
