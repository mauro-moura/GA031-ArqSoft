from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class Pipeline:
    id: str
    name: str
    nodes: List[str]


@dataclass
class ArtifactId:
    id: str


@dataclass
class StatusResponse:
    """
    Representa o status de execução de um pipeline.
    """
    pipeline_id: str
    status: str
    modules: List[Dict[str, Any]]
    logs: List[str]


@dataclass
class Event:
    """
    Representa um evento no sistema (e.g., module.finished, pipeline.started).
    """
    name: str   # renomeado de 'type' para 'name' para ficar consistente
    payload: Dict[str, Any]


@dataclass
class ValidationResult:
    """
    Representa o resultado da validação de um artefato ou pipeline.
    """
    valid: bool
    errors: List[str]
