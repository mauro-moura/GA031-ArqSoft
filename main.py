"""Simple CLI entrypoint to run the mock/demo flows.


Usage (from project root):
python main.py frontend
python main.py orchestrator
python main.py adapter
python main.py all


This script uses the in-memory mocks in pipeline_system.mocks to demonstrate the wiring between
components without needing external services.
"""

import argparse
from pipeline_system.mocks.mock_components import (
    MockDataLake, MockMessageBus, MockAdapter, MockOrchestrator, MockAPIGateway, MockFrontend
)

def run_frontend_demo():
    datalake = MockDataLake()
    bus = MockMessageBus()
    adapter = MockAdapter(bus)
    orchestrator = MockOrchestrator(adapter, datalake, bus)
    api = MockAPIGateway(orchestrator, datalake)
    frontend = MockFrontend(api)

    pipelines = frontend.load_pipelines()
    print("Loaded pipelines:")
    for p in pipelines:
        print(f" - {p.id}: {p.name} (nodes={len(p.nodes)})")

    status = frontend.start_pipeline(pipelines[0].id)
    print("Start pipeline status:", status)

def run_orchestrator_demo():
    datalake = MockDataLake()
    bus = MockMessageBus()
    adapter = MockAdapter(bus)
    orchestrator = MockOrchestrator(adapter, datalake, bus)


    pid = orchestrator.start_pipeline("demo-pipeline")
    print("Orchestrator started process:", pid)
    print("Monitor:", orchestrator.monitor_execution("demo-pipeline"))

def run_message_bus_demo():
    bus = MockMessageBus()
    bus.publish_event("test_event", {"key": "value"})
    logs = bus.get_event_logs("test_event")
    print("Published events:", logs)

def run_adapter_demo():
    bus = MockMessageBus()
    adapter = MockAdapter(bus)
    pid = adapter.execute_module("artifact://1", "/tmp/in", "/tmp/out")
    print("Adapter executed, process id:", pid)
    print("Published events count:", len(bus.get_event_logs("process_started")))

def main():
    parser = argparse.ArgumentParser(description="Run demos for the pipeline scaffold")
    parser.add_argument("entrypoint", choices=["frontend", "orchestrator", "adapter", "all"], help="which demo to run")
    args = parser.parse_args()

    if args.entrypoint == "frontend":
        run_frontend_demo()
    elif args.entrypoint == "orchestrator":
        run_orchestrator_demo()
    elif args.entrypoint == "adapter":
        run_adapter_demo()
    elif args.entrypoint == "all":
        run_frontend_demo()
        run_orchestrator_demo()
        run_adapter_demo()

if __name__ == "__main__":
    main()