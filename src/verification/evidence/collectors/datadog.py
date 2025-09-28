from __future__ import annotations
from typing import Dict, Any

def name() -> str:
    return "datadog"

def collect(params: Dict[str, Any]) -> Dict[str, Any]:
    return {"collector": "datadog", "status": "ok", "queries": []}
