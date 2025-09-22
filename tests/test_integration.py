import pytest
from pipeline_system.orchestrator import SimpleOrchestrator
from pipeline_system.message_bus import InMemoryMessageBus
from pipeline_system.datalake import InMemoryDataLake
from pipeline_system.external_module import DummyModule


def test_orchestrator_and_message_bus():
    bus = InMemoryMessageBus()
    orch = SimpleOrchestrator(message_bus=bus)
    pipeline_id = "p1"
    orch.start_pipeline(pipeline_id)

    events = bus.get_event_logs("pipeline.started")
    assert len(events) >= 1
    assert events[0]["payload"]["pipeline_id"] == pipeline_id


def test_orchestrator_and_datalake(tmp_path):
    lake = InMemoryDataLake(base_path=tmp_path)
    artifact_path = tmp_path / "artifact.zip"
    artifact_path.write_text("fake content")

    artifact_id = lake.store_artifact(str(artifact_path), {"name": "test"})
    result = lake.get_artifact(artifact_id)
    assert result["metadata"]["name"] == "test"


def test_orchestrator_and_artifactfabric(tmp_path):
    from pipeline_system.artifact_fabric import DummyArtifactFabric

    fabric = DummyArtifactFabric()
    module = DummyModule()

    prepared = fabric.prepare_environment(module, {})
    assert prepared is True

    pid = fabric.execute_module(module, "in/", "out/", {"param": 123})
    status = fabric.get_status(pid)
    assert status["status"] in ("running", "finished")
