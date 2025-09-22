
## How to install dependencies and run

Using python uv package to install dependencies.

```bash
uv sync
```

To run the project just run:

```bash
uv run code-module.py
```

## To run API test

```bash
uv run uvicorn pipeline_system.api:app --reload
```

## To run tests

```bash
uv run pytest -v tests/
```

## How to use this scaffold

1. Split sections in this file into multiple files following the markers:
   - pipeline_system/<module>.py
   - pipeline_system/mocks/mock_components.py
   - tests/unit/*.py
   - tests/integration/*.py

2. Install pytest:
   python -m pip install pytest

3. Run tests:
   pytest -q

This scaffold provides abstract interfaces for each major component described in your UML
and a set of small in-memory mocks and tests to exercise the wiring.

## Running the scaffold

1. Ensure you are in the project root (where main.py lives).
2. Create a virtual environment and install requirements (pytest) if needed:
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install pytest


3. Make the run scripts executable:
chmod +x scripts/*.sh


4. Run a demo entrypoint:
./scripts/run_frontend.sh
./scripts/run_orchestrator.sh
./scripts/run_adapter.sh
./scripts/run_all.sh


5. Run tests:
./scripts/run_tests.sh


Notes:
- If you prefer to call the script directly without the run scripts, you can run:
python3 main.py frontend

- The demos use in-memory mocks and will not perform any network or filesystem modifications beyond importing modules.
