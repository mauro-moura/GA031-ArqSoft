from abc import ABC, abstractmethod
from typing import List, Dict, Any


class DataLakeInterface(ABC):
    """
    Interface abstrata para o Data Lake da plataforma MLOps.
    
    O Data Lake é responsável pelo armazenamento e recuperação de dados, 
    modelos, artefatos e resultados de execução.
    
    Responsabilidades principais:
    - Persistir artefatos e resultados de módulos.
    - Disponibilizar caminhos de entrada e saída para execução de pipelines.
    - Consultar artefatos com base em critérios de pesquisa.
    - Garantir versionamento e rastreabilidade.
    """

    @abstractmethod
    def store_artifact(self, artifact_path: str, metadata: Dict[str, Any]) -> str:
        """
        Armazena um novo artefato no Data Lake.
        
        Args:
            artifact_path (str): Caminho do arquivo compactado (.zip) do artefato.
            metadata (Dict[str, Any]): Metadados do artefato (nome, versão, autor, etc.).
        
        Returns:
            str: Identificador único do artefato armazenado.
        """
        raise NotImplementedError

    @abstractmethod
    def get_input_path(self, module_id: str) -> str:
        """
        Retorna o caminho de entrada para um módulo específico.
        
        Args:
            module_id (str): Identificador do módulo.
        
        Returns:
            str: Caminho absoluto ou URI do diretório de entrada.
        """
        raise NotImplementedError

    @abstractmethod
    def write_output(self, module_id: str, data_path: str, metadata: Dict[str, Any]) -> str:
        """
        Escreve a saída de um módulo no Data Lake.
        
        Args:
            module_id (str): Identificador do módulo.
            data_path (str): Caminho dos dados de saída gerados.
            metadata (Dict[str, Any]): Metadados do resultado (e.g., timestamp, métricas).
        
        Returns:
            str: URI ou caminho armazenado no Data Lake.
        """
        raise NotImplementedError

    @abstractmethod
    def query_artifacts(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Consulta artefatos no Data Lake com base em critérios específicos.
        
        Args:
            query (Dict[str, Any]): Critérios de busca (e.g., nome, versão, data).
        
        Returns:
            List[Dict[str, Any]]: Lista de artefatos e seus metadados.
        """
        raise NotImplementedError

    @abstractmethod
    def get_artifact(self, artifact_id: str) -> Dict[str, Any]:
        """
        Recupera um artefato e seus metadados a partir do identificador.
        
        Args:
            artifact_id (str): Identificador único do artefato.
        
        Returns:
            Dict[str, Any]: Metadados e caminho do artefato.
        """
        raise NotImplementedError

    @abstractmethod
    def delete_artifact(self, artifact_id: str) -> bool:
        """
        Remove um artefato do Data Lake.
        
        Args:
            artifact_id (str): Identificador único do artefato.
        
        Returns:
            bool: True se a exclusão foi bem-sucedida, False caso contrário.
        """
        raise NotImplementedError
