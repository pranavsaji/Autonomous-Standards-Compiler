from __future__ import annotations
from typing import Dict, Any
# Stub; replace with real boto3 integrations

def name() -> str:
    return "aws_cloudtrail"

def collect(params: Dict[str, Any]) -> Dict[str, Any]:
    # placeholder
    return {"collector": "aws_cloudtrail", "status": "ok", "events_checked": 0}
