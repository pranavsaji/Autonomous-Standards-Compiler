from __future__ import annotations
from typing import Dict, Any
from langgraph.graph import StateGraph, END
from pydantic import BaseModel, Field
from src.standards.compiler import compile_to_controls
from src.standards.control_graph import build_control_graph, export_graph
from src.cicd.reporter import write_artifacts, build_report, write_report
from src.verification.schemas import SystemInventory
from src.verification.verifier import run_checks, detect_gaps

class PipelineState(BaseModel):
    standard: str
    text: str
    system_inventory: Dict[str, Any] = Field(default_factory=dict)
    compilation: Dict[str, Any] | None = None
    graph: Dict[str, Any] | None = None
    results: Dict[str, Any] | None = None
    report_path: str | None = None

def step_compile(state: PipelineState) -> PipelineState:
    comp = compile_to_controls(state.standard, state.text)
    g = build_control_graph(comp.obligations, comp.controls)
    gexp = export_graph(g).model_dump()
    write_artifacts([c.model_dump() for c in comp.controls], gexp)
    state.compilation = comp.model_dump()
    state.graph = gexp
    return state

def step_verify(state: PipelineState) -> PipelineState:
    inv = SystemInventory(systems=state.system_inventory)
    results = run_checks(inv)
    gaps = detect_gaps(results)
    state.results = {
        "raw": [(rid, ok, rat, ev) for rid, ok, rat, ev in results],
        "gaps": gaps
    }
    return state

def step_report(state: PipelineState) -> PipelineState:
    results = state.results["raw"]
    md = build_report(state.standard, results, state.results["gaps"])
    path = write_report(md)
    state.report_path = path
    return state

def build_pipeline():
    g = StateGraph(PipelineState)
    g.add_node("compile", step_compile)
    g.add_node("verify", step_verify)
    g.add_node("report", step_report)
    g.add_edge("compile", "verify")
    g.add_edge("verify", "report")
    g.set_entry_point("compile")
    g.set_finish_point("report")
    return g.compile()
