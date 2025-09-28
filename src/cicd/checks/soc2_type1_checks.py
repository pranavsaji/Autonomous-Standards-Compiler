from __future__ import annotations
from typing import Dict, Any, Tuple, List

# Simple Python policies-as-code. In prod, use OPA/Rego/Cedar/OSQuery/CloudQuery bindings.

def check_sso_enforced(inventory: Dict[str, Any]) -> Tuple[bool, str]:
    auth = inventory.get("systems", {}).get("auth", {})
    ok = bool(auth.get("sso_enforced", False))
    return ok, "SSO must be enforced for all users."

def check_mfa_required(inventory: Dict[str, Any]) -> Tuple[bool, str]:
    auth = inventory.get("systems", {}).get("auth", {})
    ok = bool(auth.get("mfa_required", False))
    return ok, "MFA must be required for privileged and standard users."

def check_access_revocation_process(inventory: Dict[str, Any]) -> Tuple[bool, str]:
    iam = inventory.get("systems", {}).get("iam", {})
    ok = bool(iam.get("offboarding_playbook", False))
    return ok, "Documented offboarding playbook with automated revocation within SLA."

POLICIES: List = [
    ("CC6.1-SSO", check_sso_enforced),
    ("CC6.1-MFA", check_mfa_required),
    ("CC6.2-REVOCATION", check_access_revocation_process),
]
