# src/mcp/server.py
from __future__ import annotations

from typing import Any, Dict

from src.orchestration.graph import build_pipeline, PipelineState


def _ensure_state(obj: Any) -> PipelineState:
    """
    LangGraph may return either the Pydantic model (PipelineState)
    or a plain dict, depending on configuration/version. Normalize it.
    """
    if isinstance(obj, PipelineState):
        return obj
    if isinstance(obj, dict):
        # Reconstruct PipelineState, tolerating missing keys
        return PipelineState(**obj)
    raise TypeError(f"Unexpected pipeline output type: {type(obj)}")


def compile_standard(standard: str, text: str) -> Dict[str, Any]:
    """
    Run the full pipeline: compile -> verify -> report.
    Returns a plain dict for easy JSON/Gradio use.
    """
    pipeline = build_pipeline()
    initial = PipelineState(standard=standard, text=text)
    result = pipeline.invoke(initial)
    state = _ensure_state(result)

    return {
        "standard": state.standard,
        "compilation": state.compilation,   # dict with obligations/controls
        "graph": state.graph,               # nodes/edges export
        "results": state.results,           # verification results + gaps
        "report": state.report_path,        # path to generated MD report
    }


def verify_system(standard: str, text: str, system_inventory: Dict[str, Any]) -> Dict[str, Any]:
    """
    Same pipeline, but allows injecting a system inventory (for checks/evidence).
    """
    pipeline = build_pipeline()
    initial = PipelineState(standard=standard, text=text, system_inventory=system_inventory)
    result = pipeline.invoke(initial)
    state = _ensure_state(result)

    return {
        "standard": state.standard,
        "results": state.results,
        "report": state.report_path,
        "graph": state.graph,
        "compilation": state.compilation,
    }
