import pytest

from pipeline_system.models import Event
from pipeline_system.orchestrator import SimpleOrchestrator
from pipeline_system.external_module import DummyModule


def test_full_pipeline_execution(tmp_path):
    orch = SimpleOrchestrator()
    pipeline_id = "toy_pipeline"
    exec_id = orch.start_pipeline(pipeline_id)

    # Simula módulo terminando
    orch.on_module_finished(
        Event(
            name="module.finished",
            payload={
                "pipeline_id": pipeline_id,
                "module_name": "Dummy",
                "status": "success",
                "is_last_module": True
            }
        )
    )

    history = orch.get_pipeline_history(pipeline_id)
    assert len(history) == 1
    assert history[0]["status"] == "finished"


def test_failure_handling():
    orch = SimpleOrchestrator()
    pipeline_id = "faulty_pipeline"
    orch.start_pipeline(pipeline_id)

    orch.on_module_finished(
        Event(
            name="module.finished",
            payload={
                "pipeline_id": pipeline_id,
                "module_name": "Dummy",
                "status": "failed",
                "is_last_module": True
            }
        )
    )

    history = orch.get_pipeline_history(pipeline_id)
    assert history[0]["modules"][0]["status"] == "failed"


def test_scalability_multiple_pipelines():
    orch = SimpleOrchestrator()
    ids = [orch.start_pipeline(f"p{i}") for i in range(5)]

    assert len(ids) == 5
    for pid in [f"p{i}" for i in range(5)]:
        assert orch.monitor_execution(pid).status in ("running", "finished", "stopped")
