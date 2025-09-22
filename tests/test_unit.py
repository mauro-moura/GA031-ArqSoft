
import pytest
from fastapi.testclient import TestClient
from pipeline_system.api import app

from pipeline_system.models import Event, StatusResponse, ValidationResult
from pipeline_system.orchestrator import SimpleOrchestrator
from pipeline_system.message_bus import InMemoryMessageBus

@pytest.fixture
def client():
    return TestClient(app)

def test_pipeline_functions():
    orch = SimpleOrchestrator()
    pipeline_id = "pipeline_test"
    exec_id = orch.start_pipeline(pipeline_id)

    assert isinstance(exec_id, str)
    status = orch.monitor_execution(pipeline_id)
    assert isinstance(status, StatusResponse)


def test_api_routes_mock(client):
    """
    Supondo que você tenha um FastAPI ou Flask com client de teste.
    """
    res = client.get("/pipelines")
    assert res.status_code == 200

    res = client.post("/pipelines", json={"id": "toy", "nodes": []})
    assert res.status_code in (200, 201)

    res = client.get("/pipelines/nonexistent/status")
    assert res.status_code == 404


def test_artifact_submission(tmp_path):
    artifact_zip = tmp_path / "artifact.zip"
    artifact_zip.write_text("fake zip content")

    artifact_config = {"name": "preprocessor", "version": "1.0"}
    # mock submission
    assert artifact_zip.exists()
    assert "name" in artifact_config


def test_message_bus_publish_and_subscribe():
    bus = InMemoryMessageBus()
    received = []

    def callback(event):
        received.append(event)

    sub_id = bus.subscribe_to_event("pipeline.started", callback)
    bus.publish_event("pipeline.started", {"pipeline_id": "p1"})

    assert len(received) == 1
    assert received[0]["pipeline_id"] == "p1"
    assert bus.unsubscribe_from_event(sub_id)


def test_external_module_mock():
    from pipeline_system.external_module import DummyModule
    module = DummyModule()

    assert module.check_installation() is True
    assert module.validate_params({"param": 1}).valid
    module.run("in/", "out/", {"param": 1})
    assert module.self_test() is True
