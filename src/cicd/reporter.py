from __future__ import annotations
import json, time, os
from typing import Dict, Any, List, Tuple
from jinja2 import Template
from src.config import ARTIFACTS_DIR, AUDIT_DIR

REPORT_TMPL = """# SOC2 Type I Audit Package

**Generated:** {{ ts }}
**Controls Evaluated:** {{ total }}
**Passed:** {{ passed }} | **Failed:** {{ failed }} | **Skipped:** {{ skipped }}

## Summary
{{ summary }}

## Results
{% for r in results %}
### {{ r.id }}
- Decision: **{{ "PASS" if r.passed else "FAIL" }}**
- Rationale: {{ r.rationale }}
- Evidence: `{{ r.evidence|tojson }}`
{% endfor %}
"""

def write_artifacts(controls: List[Dict[str, Any]], graph: Dict[str, Any]) -> None:
    os.makedirs(ARTIFACTS_DIR, exist_ok=True)
    with open(f"{ARTIFACTS_DIR}/controls.json", "w") as f:
        json.dump(controls, f, indent=2)
    with open(f"{ARTIFACTS_DIR}/control_graph.json", "w") as f:
        json.dump(graph, f, indent=2)

def build_report(standard: str, results: List[Tuple[str, bool, str, Dict[str, Any]]], gaps: List[str]) -> str:
    tmpl = Template(REPORT_TMPL)
    total = len(results)
    passed = sum(1 for _, ok, _, _ in results if ok)
    failed = total - passed
    skipped = 0
    return tmpl.render(
        ts=time.strftime("%Y-%m-%d %H:%M:%S"),
        total=total, passed=passed, failed=failed, skipped=skipped,
        summary=f"Gaps detected: {', '.join(gaps) if gaps else 'None'}",
        results=[{"id": rid, "passed": ok, "rationale": rat, "evidence": ev} for rid, ok, rat, ev in results]
    )

def write_report(md: str) -> str:
    os.makedirs(AUDIT_DIR, exist_ok=True)
    path = f"{AUDIT_DIR}/soc2_type1_{int(time.time())}.md"
    with open(path, "w") as f:
        f.write(md)
    return path
