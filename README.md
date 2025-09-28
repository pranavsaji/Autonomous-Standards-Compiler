# Autonomous Standards Compiler

V1 pilot: SOC2 Type I → obligations → control graph → runnable CI checks → audit package.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .[dev]
cp .env.example .env  # add OPENAI_API_KEY
python -m src.app      # launch Gradio UI
# or
python -m src.main compile --standard soc2 --text resources/standards/soc2/soc2_cc1_excerpt.md
python -m src.main verify --standard soc2 --system examples/system_inventory.json
````
## Outputs
* `artifacts/controls.json` – compiled control set
* `artifacts/control_graph.json` – nodes/edges
* `artifacts/evidence/*.json` – collected evidence
* `audit_packages/soc2_type1_<timestamp>.md` – auditor-ready report