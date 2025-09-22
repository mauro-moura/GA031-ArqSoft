from typing import List, Dict, Any
from abc import ABC, abstractmethod
from pipeline_system.models import Pipeline, ArtifactId, StatusResponse, Event


class FrontendInterface(ABC):
    """
    Interface abstrata para o Frontend da plataforma MLOps.
    
    O Frontend consome os serviços do API Gateway e apresenta as informações 
    de forma interativa ao usuário (cientista de dados, engenheiro de ML ou administrador).
    
    Responsabilidades:
    - Visualizar pipelines e artefatos disponíveis.
    - Submeter novos artefatos e iniciar pipelines.
    - Exibir status, métricas, logs e notificações em tempo real.
    - Garantir feedback claro ao usuário sobre operações bem-sucedidas ou falhas.
    """

    api_endpoint: str
    user_token: str
    user_role: str

    # ---------- Pipelines ----------

    @abstractmethod
    def load_pipelines(self) -> List[Pipeline]:
        """
        Carrega a lista de pipelines disponíveis para o usuário.
        
        Returns:
            List[Pipeline]: Lista de pipelines registrados no sistema.
        """
        raise NotImplementedError

    @abstractmethod
    def start_pipeline(self, pipeline_id: str) -> StatusResponse:
        """
        Solicita a inicialização de um pipeline.
        
        Args:
            pipeline_id (str): Identificador do pipeline.
        
        Returns:
            StatusResponse: Resposta contendo status inicial da execução.
        """
        raise NotImplementedError

    @abstractmethod
    def display_pipeline_status(self, pipeline_id: str) -> StatusResponse:
        """
        Renderiza na interface o status atual de um pipeline em execução.
        
        Args:
            pipeline_id (str): Identificador do pipeline.
        
        Returns:
            StatusResponse: Informações de status, módulos e logs.
        """
        raise NotImplementedError

    # ---------- Artefatos ----------

    @abstractmethod
    def list_artifacts(self) -> List[Dict[str, Any]]:
        """
        Lista todos os artefatos registrados no sistema.
        
        Returns:
            List[Dict[str, Any]]: Lista com metadados dos artefatos.
        """
        raise NotImplementedError

    @abstractmethod
    def submit_artifact(self, file_path: str, config: Dict[str, Any]) -> ArtifactId:
        """
        Submete um novo artefato (módulo externo) para a plataforma.
        
        Args:
            file_path (str): Caminho do pacote compactado (.zip).
            config (Dict[str, Any]): Metadados do artefato.
        
        Returns:
            ArtifactId: Identificador do artefato registrado.
        """
        raise NotImplementedError

    # ---------- Notificações e Logs ----------

    @abstractmethod
    def display_logs(self, target_id: str) -> List[str]:
        """
        Exibe logs de execução de um pipeline ou artefato.
        
        Args:
            target_id (str): Identificador do pipeline ou artefato.
        
        Returns:
            List[str]: Lista de linhas de log.
        """
        raise NotImplementedError

    @abstractmethod
    def notify_user(self, event: Event) -> None:
        """
        Notifica o usuário sobre eventos relevantes (e.g., pipeline finalizado, erro detectado).
        
        Args:
            event (Event): Evento disparado pelo sistema.
        """
        raise NotImplementedError

    @abstractmethod
    def display_error(self, message: str) -> None:
        """
        Exibe uma mensagem de erro clara ao usuário.
        
        Args:
            message (str): Mensagem de erro.
        """
        raise NotImplementedError
