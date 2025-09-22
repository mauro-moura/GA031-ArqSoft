# === FILE: scripts/run_frontend.sh ===
#!/usr/bin/env bash
# Run the frontend demo
python3 main.py frontend


# === FILE: scripts/run_orchestrator.sh ===
#!/usr/bin/env bash
# Run the orchestrator demo
python3 main.py orchestrator


# === FILE: scripts/run_adapter.sh ===
#!/usr/bin/env bash
# Run the adapter demo
python3 main.py adapter


# === FILE: scripts/run_all.sh ===
#!/usr/bin/env bash
# Run all demos sequentially
python3 main.py all


# === FILE: scripts/run_tests.sh ===
#!/usr/bin/env bash
# Run unit + integration tests
pytest -q
