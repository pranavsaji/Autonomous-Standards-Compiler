# src/standards/compiler.py
from __future__ import annotations

import json
from typing import List

from src.llm.client import build_llm, complete_json
from src.llm.prompts import (
    COMPILE_SYSTEM,
    COMPILE_USER_TEMPLATE,
    CONTROL_ENRICH_SYSTEM,
    CONTROL_ENRICH_USER_TEMPLATE,
)
from src.standards.obligations import CompilationResult, Obligation, Control

# --- Optional RAG imports (guarded so the non-RAG path works even if deps missing) ---
try:
    from src.rag.rag import build_retriever, get_context  # you added this file earlier
    _RAG_AVAILABLE = True
except Exception:
    _RAG_AVAILABLE = False


def _llm_compile_controls(standard_name: str, text: str) -> CompilationResult:
    """
    Core LLM pass:
      1) standard text -> obligations + controls (JSON)
      2) enrich controls (evidence + check_logic)
    """
    llm = build_llm()

    # Pass 1: text -> obligations & controls
    compiled = complete_json(
        llm,
        COMPILE_SYSTEM,
        COMPILE_USER_TEMPLATE.format(standard_name=standard_name, text=text),
    )

    obligations: List[Obligation] = [Obligation(**o) for o in compiled.get("obligations", [])]
    controls: List[Control] = [Control(**c) for c in compiled.get("controls", [])]

    # Pass 2: enrich controls with concrete evidence/check logic
    enriched = complete_json(
        llm,
        CONTROL_ENRICH_SYSTEM,
        CONTROL_ENRICH_USER_TEMPLATE.format(
            controls_json=json.dumps([c.model_dump() for c in controls], indent=2)
        ),
    )
    if "controls" in enriched and isinstance(enriched["controls"], list) and enriched["controls"]:
        controls = [Control(**c) for c in enriched["controls"]]

    return CompilationResult(standard=standard_name, obligations=obligations, controls=controls)


def compile_to_controls(standard_name: str, text: str) -> CompilationResult:
    """
    Default compiler (no retrieval). Feeds the provided text directly to the LLM.
    """
    return _llm_compile_controls(standard_name, text)


# --------------------- RAG-ENABLED VARIANT (optional) --------------------- #

# Focus queries to pull the most relevant SOC2 sections (tune per standard)
RAG_QUERIES: List[str] = [
    "SOC 2 CC6 logical access security requirements",
    "authentication MFA SSO SOC 2 CC6.1 CC6.2",
    "user provisioning deprovisioning evidence CC6.2",
    "board oversight internal control CC1",
    "change management access controls SOC 2",
]


def compile_to_controls_rag(standard_name: str, full_text: str) -> CompilationResult:
    """
    RAG path: chunk + embed the whole PDF/text, retrieve focused context using RAG_QUERIES,
    then run the same LLM compiler on the smaller, relevant context.
    """
    if not _RAG_AVAILABLE:
        # Fallback so the app doesn't crash when rag module/deps aren't present.
        return _llm_compile_controls(standard_name, full_text)

    retriever = build_retriever(full_text, chunk_size=1800, chunk_overlap=200, k=6)
    focused_context = get_context(retriever, RAG_QUERIES)
    # If retrieval returns too little (e.g., tiny PDFs), fall back to full text.
    text_for_llm = focused_context if focused_context and len(focused_context) > 500 else full_text
    return _llm_compile_controls(standard_name, text_for_llm)
