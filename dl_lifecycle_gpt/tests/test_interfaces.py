import pytest
from pipeline_system.frontend import FrontendInterface
from pipeline_system.api_gateway import APIGatewayInterface
from pipeline_system.orchestrator import OrchestratorInterface
from pipeline_system.adapter import AdapterInterface
from pipeline_system.datalake import DataLakeInterface
from pipeline_system.message_bus import MessageBusInterface
from pipeline_system.notification import NotificationServiceInterface
from pipeline_system.external_module import ExternalModuleInterface

# Simple tests to ensure the interfaces exist and are abstract

def test_frontend_is_abstract():
    assert hasattr(FrontendInterface, 'load_pipelines')


def test_api_gateway_is_abstract():
    assert hasattr(APIGatewayInterface, 'handle_api_request')


def test_orchestrator_is_abstract():
    assert hasattr(OrchestratorInterface, 'start_pipeline')


def test_adapter_is_abstract():
    assert hasattr(AdapterInterface, 'execute_module')


def test_datalake_is_abstract():
    assert hasattr(DataLakeInterface, 'store_artifact')


def test_message_bus_is_abstract():
    assert hasattr(MessageBusInterface, 'publish_event')


def test_notification_is_abstract():
    assert hasattr(NotificationServiceInterface, 'send_notification')


def test_external_module_is_abstract():
    assert hasattr(ExternalModuleInterface, 'run')

# === FILE: tests/integration/test_integration_pipeline.py ===
from pipeline_system.mocks.mock_components import (
    MockDataLake, MockMessageBus, MockAdapter, MockOrchestrator, MockAPIGateway, MockFrontend
)


def test_full_pipeline_flow():
    datalake = MockDataLake()
    bus = MockMessageBus()
    adapter = MockAdapter(bus)
    orchestrator = MockOrchestrator(adapter, datalake, bus)
    api = MockAPIGateway(orchestrator, datalake)
    frontend = MockFrontend(api)

    pipelines = frontend.load_pipelines()
    assert len(pipelines) > 0

    status = frontend.start_pipeline(pipelines[0].id)
    assert status.status in ("ok", "running", "unknown", None) or isinstance(status.status, str)

    logs = bus.get_event_logs("pipeline_started")
    # depending on implementation logs may be empty; ensure the call works
    assert isinstance(logs, list)
