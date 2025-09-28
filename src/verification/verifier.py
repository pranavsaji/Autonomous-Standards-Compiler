from __future__ import annotations
from typing import Dict, Any, List, Tuple
from src.verification.schemas import SystemInventory
from src.cicd.checks.soc2_type1_checks import POLICIES

def run_checks(inventory: SystemInventory) -> List[Tuple[str, bool, str, Dict[str, Any]]]:
    results = []
    inv = inventory.model_dump()
    for policy_id, fn in POLICIES:
        ok, rationale = fn(inv)
        # Evidence is trivial in V1; in prod, bind collectors and log extracts
        evidence = {"source": "inventory", "signal": policy_id, "value": ok}
        results.append((policy_id, ok, rationale, evidence))
    return results

def detect_gaps(results: List[Tuple[str, bool, str, Dict[str, Any]]]) -> List[str]:
    return [rid for rid, ok, _, _ in results if not ok]
