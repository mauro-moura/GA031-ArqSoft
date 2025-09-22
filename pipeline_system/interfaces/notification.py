from abc import ABC, abstractmethod
from typing import Dict, List
from pipeline_system.models import Event


class NotificationServiceInterface(ABC):
    """
    Interface abstrata para o Serviço de Notificação da plataforma MLOps.
    
    Responsabilidades:
    - Enviar notificações a usuários quando eventos relevantes ocorrem (e.g., pipeline finalizado, falha em módulo).
    - Suportar múltiplos canais (ex.: e-mail, webhook, Slack, SMS).
    - Gerenciar preferências de notificação por usuário.
    """

    notification_channels: Dict[str, List[str]] = {}

    @abstractmethod
    def send_notification(self, user_id: str, event: Event) -> bool:
        """
        Envia uma notificação para um usuário com base em um evento do sistema.
        
        Args:
            user_id (str): Identificador único do usuário.
            event (Event): Evento que gerou a notificação.
        
        Returns:
            bool: True se o envio foi bem-sucedido, False caso contrário.
        """
        raise NotImplementedError

    @abstractmethod
    def register_channel(self, user_id: str, channel: str) -> None:
        """
        Registra um novo canal de notificação para o usuário.
        
        Args:
            user_id (str): Identificador do usuário.
            channel (str): Canal (ex.: 'email', 'slack', 'webhook').
        """
        raise NotImplementedError

    @abstractmethod
    def remove_channel(self, user_id: str, channel: str) -> None:
        """
        Remove um canal de notificação de um usuário.
        
        Args:
            user_id (str): Identificador do usuário.
            channel (str): Canal a ser removido.
        """
        raise NotImplementedError

    @abstractmethod
    def list_channels(self, user_id: str) -> List[str]:
        """
        Lista os canais de notificação configurados para um usuário.
        
        Args:
            user_id (str): Identificador do usuário.
        
        Returns:
            List[str]: Canais associados ao usuário.
        """
        raise NotImplementedError
