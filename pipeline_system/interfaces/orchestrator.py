
from abc import ABC, abstractmethod
from typing import Dict
from ..models import Event

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from pipeline_system.models import Event, StatusResponse


class OrchestratorInterface(ABC):
    """
    Interface abstrata para o Orquestrador da plataforma MLOps agnóstica.
    
    Responsabilidades principais:
    - Iniciar e coordenar pipelines.
    - Monitorar a execução e interagir com módulos externos.
    - Reagir a eventos publicados no barramento de mensagens.
    - Garantir reprodutibilidade, rastreabilidade e tolerância a falhas.
    """
    
    active_pipelines: Dict[str, Any] = {}
    resource_allocator: Any = None

    def init__(self):
        super().__init__()

    @abstractmethod
    def start_pipeline(self, pipeline_id: str) -> str:
        """
        Inicia a execução de um pipeline específico.
        
        Args:
            pipeline_id (str): Identificador único do pipeline.
        
        Returns:
            str: Identificador da execução iniciada.
        """
        raise NotImplementedError

    @abstractmethod
    def stop_pipeline(self, pipeline_id: str) -> bool:
        """
        Interrompe a execução de um pipeline em andamento.
        
        Args:
            pipeline_id (str): Identificador do pipeline em execução.
        
        Returns:
            bool: True se a interrupção foi bem-sucedida, False caso contrário.
        """
        raise NotImplementedError

    @abstractmethod
    def on_module_finished(self, event: Event) -> None:
        """
        Manipula eventos de conclusão de módulos, decidindo próximos passos do pipeline.
        
        Args:
            event (Event): Evento indicando finalização de um módulo, incluindo status,
                           logs e local de saída no DataLake.
        """
        raise NotImplementedError

    @abstractmethod
    def monitor_execution(self, pipeline_id: str) -> StatusResponse:
        """
        Monitora a execução de um pipeline, consolidando informações de estado.
        
        Args:
            pipeline_id (str): Identificador do pipeline.
        
        Returns:
            StatusResponse: Estrutura contendo status detalhado, logs,
                                  artefatos gerados e métricas de execução.
        """
        raise NotImplementedError

    @abstractmethod
    def trigger_by_event(self, data_event: Event) -> Optional[str]:
        """
        Dispara automaticamente pipelines ou módulos em resposta a eventos externos.
        
        Args:
            data_event (Event): Evento de dados ou atualização no DataLake.
        
        Returns:
            Optional[str]: Identificador do pipeline disparado, se aplicável.
        """
        raise NotImplementedError

    @abstractmethod
    def publish_event(self, event: Event) -> None:
        """
        Publica eventos relevantes no barramento de mensagens.
        
        Args:
            event (Event): Evento a ser publicado (e.g., pipeline.started, module.finished).
        """
        raise NotImplementedError

    @abstractmethod
    def get_pipeline_history(self, pipeline_id: str) -> List[Dict[str, Any]]:
        """
        Retorna o histórico de execuções de um pipeline.
        
        Args:
            pipeline_id (str): Identificador do pipeline.
        
        Returns:
            List[Dict[str, Any]]: Lista de execuções anteriores com metadados.
        """
        raise NotImplementedError
