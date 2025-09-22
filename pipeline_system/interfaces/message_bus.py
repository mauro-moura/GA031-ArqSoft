from abc import ABC, abstractmethod
from typing import Callable, List, Dict, Any


class MessageBusInterface(ABC):
    """
    Interface abstrata para o barramento de mensagens (Message Bus).
    
    Responsabilidades:
    - Publicar eventos assíncronos que descrevem mudanças no sistema.
    - Permitir que módulos assinem eventos específicos e registrem callbacks.
    - Armazenar e disponibilizar logs de eventos para auditoria e rastreabilidade.
    
    Essa interface garante o desacoplamento entre componentes do sistema,
    seguindo o estilo arquitetural event-driven.
    """

    event_listeners: Dict[str, List[Callable[[Dict[str, Any]], None]]] = {}
    
    @abstractmethod
    def publish_event(self, event_type: str, payload: Dict[str, Any]) -> str:
        """
        Publica um novo evento no barramento.
        
        Args:
            event_type (str): Tipo do evento (ex.: 'pipeline.started', 'module.finished').
            payload (Dict[str, Any]): Dados associados ao evento.
        
        Returns:
            str: Identificador único do evento publicado.
        """
        raise NotImplementedError

    @abstractmethod
    def subscribe_to_event(self, event_type: str, callback: Callable[[Dict[str, Any]], None]) -> str:
        """
        Assina um tipo de evento e registra uma função de callback.
        
        Args:
            event_type (str): Tipo do evento de interesse.
            callback (Callable): Função a ser chamada quando o evento ocorrer.
        
        Returns:
            str: Identificador da assinatura (subscription_id).
        """
        raise NotImplementedError

    @abstractmethod
    def unsubscribe_from_event(self, subscription_id: str) -> bool:
        """
        Remove uma assinatura ativa do barramento.
        
        Args:
            subscription_id (str): Identificador da assinatura.
        
        Returns:
            bool: True se a remoção foi bem-sucedida, False caso contrário.
        """
        raise NotImplementedError

    @abstractmethod
    def get_event_logs(self, event_type: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Retorna os logs de eventos publicados de um tipo específico.
        
        Args:
            event_type (str): Tipo do evento.
            limit (int): Número máximo de eventos a retornar (default: 100).
        
        Returns:
            List[Dict[str, Any]]: Lista de eventos com payload e metadados.
        """
        raise NotImplementedError
