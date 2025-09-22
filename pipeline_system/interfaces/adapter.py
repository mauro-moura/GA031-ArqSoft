from abc import ABC, abstractmethod
from typing import Dict, Any, Iterator
from pipeline_system.models import Event, StatusResponse
from pipeline_system.interfaces.external_module import ExternalModuleInterface


class ArtifactFabricInterface(ABC):
    """
    Interface da Fábrica de Artefatos (Artifact Fabric).
    É responsável por gerenciar a execução de módulos externos (ExternalModule).
    Chamado pelo Orquestrador, serve como camada de abstração entre o sistema e os artefatos.
    """

    execution_envs: Dict[str, Any] = {}
    active_processes: Dict[str, Any] = {}
    ioPaths: Dict[str, Any] = {}

    @abstractmethod
    def prepare_environment(self, module: ExternalModuleInterface, params: Dict[str, Any]) -> bool:
        """
        Prepara o ambiente do módulo chamando install + check_installation.
        Retorna True se o módulo está pronto para execução.
        """
        raise NotImplementedError

    @abstractmethod
    def execute_module(self, module: ExternalModuleInterface, input_path: str, output_path: str, params: Dict[str, Any]) -> str:
        """
        Executa o módulo externo chamando module.run().
        Retorna um process_id (string) para rastrear execução.
        """
        raise NotImplementedError

    @abstractmethod
    def stream_logs(self, process_id: str) -> Iterator[str]:
        """
        Disponibiliza logs em tempo real do processo associado.
        """
        raise NotImplementedError

    @abstractmethod
    def get_status(self, process_id: str) -> StatusResponse:
        """
        Retorna o status atual do processo (running, finished, failed) e metadados.
        """
        raise NotImplementedError

    @abstractmethod
    def handle_failure(self, process_id: str, error: Exception) -> Dict[str, Any]:
        """
        Trata falhas durante a execução, retornando um relatório detalhado do erro.
        """
        raise NotImplementedError
