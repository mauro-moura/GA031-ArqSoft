from dataclasses import dataclass
from typing import Any, Dict, List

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
    status: str
    detail: Dict[str, Any]

@dataclass
class Event:
    type: str
    payload: Dict[str, Any]

@dataclass
class ValidationResult:
    valid: bool
    errors: List[str]
