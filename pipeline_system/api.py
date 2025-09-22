from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any

# Estruturas simples (substitui models reais para mock)
class PipelineConfig(BaseModel):
    id: str
    nodes: List[str] = []

class ArtifactConfig(BaseModel):
    name: str
    version: str

# Estado em memória
pipelines: Dict[str, PipelineConfig] = {}
artifacts: Dict[str, ArtifactConfig] = {}

app = FastAPI(title="Pipeline System API")


# -------- Pipelines --------
@app.get("/pipelines")
def list_pipelines() -> List[Dict[str, Any]]:
    return [p.dict() for p in pipelines.values()]

@app.post("/pipelines")
def register_pipeline(config: PipelineConfig):
    if config.id in pipelines:
        raise HTTPException(status_code=400, detail="Pipeline already exists")
    pipelines[config.id] = config
    return {"id": config.id}

@app.get("/pipelines/{pipeline_id}/status")
def get_pipeline_status(pipeline_id: str):
    if pipeline_id not in pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return {"id": pipeline_id, "status": "running"}


# -------- Artifacts --------
@app.get("/artifacts")
def list_artifacts() -> List[Dict[str, Any]]:
    return [a.dict() for a in artifacts.values()]

@app.post("/artifacts")
def register_artifact(config: ArtifactConfig):
    artifact_id = f"{config.name}:{config.version}"
    artifacts[artifact_id] = config
    return {"id": artifact_id}

@app.get("/artifacts/{artifact_id}/status")
def get_artifact_status(artifact_id: str):
    if artifact_id not in artifacts:
        raise HTTPException(status_code=404, detail="Artifact not found")
    return {"id": artifact_id, "status": "ready"}
