from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional

class APIGatewayInterface(ABC):
    """
    Interface abstrata para o API Gateway da plataforma MLOps agnóstica.
    
    O API Gateway atua como ponto único de entrada, permitindo que usuários
    ou o frontend interajam com a plataforma. Ele roteia chamadas para os
    serviços internos (Orchestrator, ArtifactFabric, DataLake).
    
    Responsabilidades principais:
    - Registrar e consultar pipelines e artefatos.
    - Iniciar, interromper e monitorar pipelines.
    - Executar testes e instalações de artefatos.
    - Disponibilizar status e logs de execução.
    """

    security_config = {
        "enable_auth": True,
        "auth_method": "token",
        "token_expiry": 3600
    }
    
    def __init__(self):
        self.api_routes = {
            "register_pipeline": self.register_pipeline,
            "list_pipelines": self.list_pipelines,
            "start_pipeline": self.start_pipeline,
            "stop_pipeline": self.stop_pipeline,
            "get_pipeline_status": self.get_pipeline_status,
            "register_artifact": self.register_artifact,
            "list_artifacts": self.list_artifacts,
            "run_artifact": self.run_artifact,
            "get_artifact_status": self.get_artifact_status,
            "run_artifact_tests": self.run_artifact_tests,
            "get_logs": self.get_logs,
            }

    # ----------- Pipelines -----------

    @abstractmethod
    def register_pipeline(self, pipeline_config: Dict[str, Any]) -> str:
        """
        Registra um novo pipeline na plataforma.
        
        Args:
            pipeline_config (Dict[str, Any]): Configuração do pipeline (grafo de execução).
        
        Returns:
            str: Identificador único do pipeline registrado.
        """
        raise NotImplementedError

    @abstractmethod
    def list_pipelines(self) -> List[Dict[str, Any]]:
        """
        Retorna a lista de pipelines registrados.
        """
        raise NotImplementedError

    @abstractmethod
    def start_pipeline(self, pipeline_id: str) -> str:
        """
        Inicia a execução de um pipeline específico.
        
        Args:
            pipeline_id (str): Identificador do pipeline.
        
        Returns:
            str: Identificador único da execução iniciada.
        """
        raise NotImplementedError

    @abstractmethod
    def stop_pipeline(self, pipeline_id: str) -> bool:
        """
        Interrompe a execução de um pipeline.
        
        Returns:
            bool: True se a interrupção foi bem-sucedida, False caso contrário.
        """
        raise NotImplementedError

    @abstractmethod
    def get_pipeline_status(self, pipeline_id: str) -> Dict[str, Any]:
        """
        Consulta o status atual de um pipeline.
        Inclui informações sobre módulos, logs e artefatos produzidos.
        """
        raise NotImplementedError

    # ----------- Artefatos -----------

    @abstractmethod
    def register_artifact(self, artifact_config: Dict[str, Any]) -> str:
        """
        Registra um novo artefato (módulo externo).
        
        Args:
            artifact_config (Dict[str, Any]): Metadados e requisitos do artefato.
        
        Returns:
            str: Identificador único do artefato registrado.
        """
        raise NotImplementedError

    @abstractmethod
    def list_artifacts(self) -> List[Dict[str, Any]]:
        """
        Retorna a lista de artefatos registrados.
        """
        raise NotImplementedError

    @abstractmethod
    def run_artifact(self, artifact_id: str, input_path: str, output_path: str, params: Optional[Dict[str, Any]] = None) -> str:
        """
        Executa um artefato individualmente.
        
        Args:
            artifact_id (str): Identificador do artefato.
            input_path (str): Caminho dos dados de entrada.
            output_path (str): Caminho para salvar a saída.
            params (Dict[str, Any], opcional): Parâmetros adicionais do módulo.
        
        Returns:
            str: Identificador da execução.
        """
        raise NotImplementedError

    @abstractmethod
    def get_artifact_status(self, artifact_id: str) -> Dict[str, Any]:
        """
        Consulta o status atual da execução de um artefato.
        """
        raise NotImplementedError

    @abstractmethod
    def run_artifact_installation(self, artifact_id: str) -> bool:
        """
        Executa o processo de instalação do artefato (install.sh).
        
        Returns:
            bool: True se a instalação foi bem-sucedida, False caso contrário.
        """
        raise NotImplementedError

    @abstractmethod
    def run_artifact_tests(self, artifact_id: str) -> bool:
        """
        Executa os testes de um artefato para validar sua execução.
        
        Returns:
            bool: True se os testes foram bem-sucedidos.
        """
        raise NotImplementedError

    # ----------- Logs -----------

    @abstractmethod
    def get_logs(self, target_id: str) -> List[str]:
        """
        Retorna os logs de execução de um pipeline ou artefato.
        
        Args:
            target_id (str): Identificador do pipeline ou artefato.
        
        Returns:
            List[str]: Lista de linhas de log.
        """
        raise NotImplementedError
