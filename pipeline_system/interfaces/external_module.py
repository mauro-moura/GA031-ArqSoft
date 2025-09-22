from abc import ABC, abstractmethod
from typing import Dict, Any
from pipeline_system.models import ValidationResult


class ExternalModuleInterface(ABC):
    """
    Interface para módulos externos (artefatos) que serão integrados ao sistema de pipelines.

    O desenvolvedor deve implementar essa interface para que o módulo seja compatível.
    """

    @abstractmethod
    def install(self, params: Dict[str, Any]) -> None:
        """
        Instala dependências necessárias para o módulo (equivalente ao install.sh).
        Pode incluir criação de ambientes virtuais ou configuração de pacotes.
        """
        raise NotImplementedError

    @abstractmethod
    def check_installation(self) -> bool:
        """
        Verifica se a instalação foi concluída com sucesso.
        Retorna True se o ambiente está pronto para execução.
        """
        raise NotImplementedError

    @abstractmethod
    def validate_params(self, params: Dict[str, Any]) -> ValidationResult:
        """
        Valida os parâmetros fornecidos para o módulo.
        Retorna ValidationResult com erros, se existirem.
        """
        raise NotImplementedError

    @abstractmethod
    def run(self, input_path: str, output_path: str, params: Dict[str, Any]) -> None:
        """
        Executa a lógica principal do módulo (equivalente ao run.sh).
        Deve ler os dados em input_path, processá-los e gravar a saída em output_path.
        """
        raise NotImplementedError

    @abstractmethod
    def cleanup(self) -> None:
        """
        Realiza limpeza após a execução (e.g., remover arquivos temporários, liberar memória).
        """
        raise NotImplementedError

    @abstractmethod
    def self_test(self) -> bool:
        """
        Executa testes internos para garantir que o módulo está funcionando corretamente.
        Retorna True se passou nos testes, False caso contrário.
        """
        raise NotImplementedError
