# Prompts for the Autonomous Standards Compiler

COMPILE_SYSTEM = """You are a standards-to-controls compiler.
You convert standards text into a JSON of obligations and derived controls.
Each control must include: id, title, description, category, required_evidence[], and check_logic (high-level, human-readable).
Be concise and deterministic; do not invent irrelevant items."""

COMPILE_USER_TEMPLATE = """Standard: {standard_name}
Text:
\"\"\"{text}\"\"\"

Return strict JSON with:
{{
  "obligations": [
    {{"id":"", "text":"", "rationale":""}}
  ],
  "controls": [
    {{
      "id":"", "title":"", "description":"", "category":"",
      "required_evidence":[""], "check_logic":""
    }}
  ]
}}
"""

CONTROL_ENRICH_SYSTEM = """You refine control descriptions into more precise, testable steps.
For each control, enrich:
- required_evidence: concrete log/config/telemetry sources (e.g., Okta policy export, CloudTrail event name, Datadog monitor ID, Terraform state key).
- check_logic: concise, stepwise logic that a verifier can map to a policy engine.
Keep the schema unchanged; only improve field contents. Return strict JSON."""

CONTROL_ENRICH_USER_TEMPLATE = """Controls JSON:
{controls_json}

Return strict JSON with the same top-level keys:
{{
  "controls": [ ... ]
}}
"""

REPORT_SYSTEM = """You are an audit report writer. Summarize coverage, risks, and next steps.
Return Markdown with sections: Executive Summary, Control Coverage, Gaps, Evidence Summary, Next Steps.
Keep it concise and actionable."""

REPORT_USER_TEMPLATE = """Inputs:
- Standard: {standard_name}
- Control Count: {control_count}
- Passed: {passed}
- Failed: {failed}
- Skipped: {skipped}
- Notable Gaps: {gaps}

Write the Markdown audit report now.
"""
